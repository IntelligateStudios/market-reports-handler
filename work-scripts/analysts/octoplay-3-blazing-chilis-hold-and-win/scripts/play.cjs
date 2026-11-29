// Plays the public demo of 3 Blazing Chilis Hold And Win at 1280x720 with the browser's own name: START, the opening,
// the help pages, N base spins (two JPEG frames a spin; a bonus splash START is pressed if it shows), then the free-play
// Buy Feature (1115,650; OK 708,511) and the bonus (spin pressed, a frame each, up to the minutes given).
// Args: out folder, base spins, bonus minutes. Writes frames to the folder and a log line per event to stdout.
const { chromium } = require('playwright'); const zlib = require('zlib');
(async () => {
  const out = process.argv[2]; const spins = Number(process.argv[3] || 40); const bonusMin = Number(process.argv[4] || 12);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 92 });
  const px = async (x, y) => { const buf = await p.screenshot({ clip: { x, y, width: 1, height: 1 } }); let o = 8, idat = []; while (o < buf.length) { const len = buf.readUInt32BE(o), type = buf.toString('ascii', o + 4, o + 8); if (type === 'IDAT') idat.push(buf.subarray(o + 8, o + 8 + len)); o += 12 + len; } const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; };
  const white = async (x, y) => (await px(x, y)).every((v) => v > 240);
  const startVisible = async () => { for (const y of [650, 654, 660, 668]) if ((await white(575, y)) && (await white(705, y))) return true; return false; };
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/3-blazing-chilis-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  for (let i = 0; i < 90 && !(await startVisible()); i++) await p.waitForTimeout(2000);
  await p.waitForTimeout(3000); await shot('00-intro'); await p.mouse.click(640, 654); console.log('started');
  for (let i = 0; i < 10; i++) { await p.waitForTimeout(2500); await shot(`01-open-${String(i).padStart(2, '0')}`); }
  await p.waitForTimeout(15000); await shot('02-base');
  await p.mouse.click(227, 711); await p.waitForTimeout(3500); await shot('h00');
  for (let i = 1; i <= 16; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 520); await p.waitForTimeout(900); await shot(`h${String(i).padStart(2, '0')}`); }
  await p.keyboard.press('Escape'); await p.waitForTimeout(1500); await shot('h99-after'); console.log('help done');
  let bonus = 0;
  const playBonus = async (minutes) => {
    const t0 = Date.now(); let i = 1;
    while (Date.now() - t0 < minutes * 60000) {
      await p.mouse.click(1216, 650); await p.waitForTimeout(1500); await shot(`b${bonus}-${String(i++).padStart(3, '0')}`);
      if (await startVisible()) { await p.waitForTimeout(1500); await shot(`b${bonus}-${String(i++).padStart(3, '0')}-start`); await p.mouse.click(640, 656); console.log('START pressed at frame', i); }
    }
  };
  for (let s = 1; s <= spins; s++) {
    const id = String(s).padStart(3, '0');
    await p.mouse.click(1216, 650); await p.waitForTimeout(2200); await shot(`s${id}-a`); await p.waitForTimeout(2600); await shot(`s${id}-b`);
    if (await startVisible()) { bonus++; console.log('bonus splash at spin', s); await shot(`b${bonus}-000-splash`); await p.mouse.click(640, 656); await playBonus(6); }
  }
  console.log('base done'); await p.waitForTimeout(6000);
  bonus++; await p.mouse.click(1115, 650); await p.waitForTimeout(4000); await shot(`buy-1-window`);
  await p.mouse.click(708, 511); await p.waitForTimeout(3000); await shot(`buy-2-after-ok`); console.log('buy pressed');
  for (let i = 0; i < 40; i++) { await p.waitForTimeout(3000); await shot(`buy-3-wait-${String(i).padStart(2, '0')}`); if (await startVisible()) { console.log('splash START', i); await p.mouse.click(640, 656); break; } }
  await playBonus(bonusMin);
  await shot('99-end'); console.log('done'); await b.close();
})();
