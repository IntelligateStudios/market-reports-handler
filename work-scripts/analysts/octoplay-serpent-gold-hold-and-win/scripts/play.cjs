// Plays the public demo at 1280x720 with the browser's own name: START, the opening sequence, N base spins (two JPEG frames a spin),
// a bonus if its splash START shows (white box near 570,668: press it, then press spin and save frames for up to 5 minutes),
// then, with "help" as argument 4, the help pages. Argument 5 "extra" turns the game's Extra Chance option on first.
// Writes frames to the folder given and a log line per event to stdout.
const { chromium } = require('playwright'); const zlib = require('zlib');
(async () => {
  const out = process.argv[2]; const spins = Number(process.argv[3] || 60); const help = process.argv[4] === 'help'; const extra = process.argv[5] === 'extra';
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 92 });
  const px = async (x, y) => { const buf = await p.screenshot({ clip: { x, y, width: 1, height: 1 } }); let o = 8, idat = []; while (o < buf.length) { const len = buf.readUInt32BE(o), type = buf.toString('ascii', o + 4, o + 8); if (type === 'IDAT') idat.push(buf.subarray(o + 8, o + 8 + len)); o += 12 + len; } const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; };
  const white = async (x, y) => (await px(x, y)).every((v) => v > 240);
  const startVisible = async () => (await white(585, 650)) && (await white(695, 650)) || (await white(570, 668)) && (await white(710, 668));
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/serpent-gold-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  for (let i = 0; i < 90 && !(await white(580, 650) && await white(700, 650)); i++) await p.waitForTimeout(2000);
  await p.waitForTimeout(3000); await shot('00-intro'); await p.mouse.click(640, 654); console.log('started');
  for (let i = 0; i < 12; i++) { await p.waitForTimeout(2500); await shot(`01-open-${String(i).padStart(2, '0')}`); }
  await p.waitForTimeout(20000); await shot('02-base');
  if (extra) { await p.mouse.click(1115, 650); await p.waitForTimeout(4000); await shot('03-extra-window'); await p.mouse.click(480, 380); await p.waitForTimeout(2500); await shot('03-extra-picked'); await p.mouse.click(708, 511); await p.waitForTimeout(4000); await shot('03-extra-on'); }
  let bonus = 0;
  for (let s = 1; s <= spins; s++) {
    const id = String(s).padStart(3, '0');
    await p.mouse.click(1216, 650); await p.waitForTimeout(2200); await shot(`s${id}-a`); await p.waitForTimeout(2600); await shot(`s${id}-b`);
    if (await startVisible()) {
      bonus++; console.log('bonus splash at spin', s); await p.waitForTimeout(1500); await shot(`b${bonus}-000-splash`); await p.mouse.click(640, 656);
      const t0 = Date.now(); let i = 1, quiet = 0;
      while (Date.now() - t0 < 300000) {
        await p.mouse.click(1216, 650); await p.waitForTimeout(1300); await shot(`b${bonus}-${String(i++).padStart(3, '0')}`);
        if (await startVisible()) { await p.waitForTimeout(1500); await shot(`b${bonus}-${String(i++).padStart(3, '0')}-start`); await p.mouse.click(640, 656); console.log('START again at frame', i); }
      }
    }
  }
  await p.waitForTimeout(8000); await shot('90-after');
  if (help) {
    await p.mouse.click(215, 711); await p.waitForTimeout(3500); await shot('h00');
    for (let i = 1; i <= 16; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 520); await p.waitForTimeout(900); await shot(`h${String(i).padStart(2, '0')}`); }
  }
  console.log('done'); await b.close();
})();
