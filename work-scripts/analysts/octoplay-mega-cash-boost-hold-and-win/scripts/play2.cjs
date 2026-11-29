// Plays the public demo at 1280x720 with the browser's own name: START, turns Extra Chance on (free-play money), then spins
// (one frame per spin) until the Hold & Win splash shows its START button; presses it and saves a frame every ~1.5 s through the bonus.
// Args: out folder, max spins, bonus seconds, "extra" to turn Extra Chance on. Writes PNG frames and prints what it did.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2]; const spins = Number(process.argv[3] || 80); const bonusSecs = Number(process.argv[4] || 150); const extra = process.argv[5] === 'extra';
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  const zlib = require('zlib');
  // the shell's START button is a white box drawn in the page at about 548..732 x 630..690: read two pixels of it
  const px = async (x, y) => { const buf = await p.screenshot({ clip: { x, y, width: 1, height: 1 } }); let o = 8, idat = []; while (o < buf.length) { const len = buf.readUInt32BE(o), type = buf.toString('ascii', o + 4, o + 8); if (type === 'IDAT') idat.push(buf.subarray(o + 8, o + 8 + len)); o += 12 + len; } const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; };
  const white = async (x, y) => (await px(x, y)).every((v) => v > 240);
  const startVisible = async () => (await white(570, 668)) && (await white(710, 668));
  const start = { click: () => p.mouse.click(640, 660) };
  const texts = async () => (await p.$$eval('button, [role=button]', (els) => els.map((e) => { const r = e.getBoundingClientRect(); return (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ') + '@' + Math.round(r.x + r.width / 2) + ',' + Math.round(r.y + r.height / 2); }))).join(' | ');
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/mega-cash-boost-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  for (let i = 0; i < 90 && !(await white(570, 660) && await white(710, 660)); i++) await p.waitForTimeout(2000);
  await p.waitForTimeout(3000); await shot('a-intro'); await start.click();
  await p.waitForTimeout(45000); await shot('a0-base'); console.log('base:', await texts());
  if (extra) {
    await p.mouse.click(1115, 650); await p.waitForTimeout(4000); await shot('a1-extra-panel'); console.log('panel:', await texts());
    const act = p.getByText(/^activate$/i).first();
    if (await act.count()) { await act.click(); await p.waitForTimeout(3000); }
    await shot('a2-extra-after'); console.log('after:', await texts());
  }
  let bonus = 0;
  for (let s = 1; s <= spins; s++) {
    await p.mouse.click(1216, 650); await p.waitForTimeout(5000);
    const n = String(s).padStart(2, '0'); await shot(`s${n}`);
    if (await startVisible()) {
      bonus++; console.log('bonus splash at spin', s);
      await p.waitForTimeout(1500); await shot(`b${bonus}-000-splash`); await start.click();
      const t0 = Date.now(); let i = 1;
      while (Date.now() - t0 < bonusSecs * 1000) {
        await p.waitForTimeout(1200); await shot(`b${bonus}-${String(i++).padStart(3, '0')}`);
        if (await startVisible()) { await start.click(); console.log('START again at frame', i); }
      }
      if (bonus >= 1) { for (let k = 0; k < 4; k++) { await p.mouse.click(1216, 650); await p.waitForTimeout(5000); await shot(`z${k}`); } break; }
    }
  }
  console.log('done, bonus', bonus); await b.close();
})();
