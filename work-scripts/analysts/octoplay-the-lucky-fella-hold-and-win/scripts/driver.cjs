// Opens the public demo at 1280x720 with the browser's own name and then does what lines appended to <out>/cmd.txt say:
//   (in the bonus the spin button is pressed for every respin)
//   click x,y | shot name | wait seconds | auto N (spin up to N times, one frame per spin; when the bonus splash's white START
//   box shows, press it and save a frame every ~1.3 s until the base game's controls answer again) | quit
// Writes PNG frames to <out> and a line per command to stdout.
const { chromium } = require('playwright'); const fs = require('fs'); const zlib = require('zlib');
(async () => {
  const out = process.argv[2]; const cmdFile = out + '/cmd.txt'; fs.writeFileSync(cmdFile, '');
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  const px = async (x, y) => { const buf = await p.screenshot({ clip: { x, y, width: 1, height: 1 } }); let o = 8, idat = []; while (o < buf.length) { const len = buf.readUInt32BE(o), type = buf.toString('ascii', o + 4, o + 8); if (type === 'IDAT') idat.push(buf.subarray(o + 8, o + 8 + len)); o += 12 + len; } const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; };
  const white = async (x, y) => (await px(x, y)).every((v) => v > 240);
  const startVisible = async () => (await white(570, 668)) && (await white(710, 668));
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/the-lucky-fella-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  for (let i = 0; i < 90 && !(await white(570, 654) && await white(710, 654)); i++) await p.waitForTimeout(2000);
  await p.waitForTimeout(3000); await p.mouse.click(640, 654); console.log("started");
  let done = 0, spinNo = 0, bonus = 0;
  for (;;) {
    const lines = fs.readFileSync(cmdFile, 'utf8').split('\n').filter(Boolean);
    if (done >= lines.length) { await p.waitForTimeout(1000); continue; }
    const [c, a] = lines[done++].split(' ');
    if (c === 'quit') break;
    if (c === 'click') { const [x, y] = a.split(',').map(Number); await p.mouse.click(x, y); }
    if (c === 'shot') await shot(a);
    if (c === 'wait') await p.waitForTimeout(Number(a) * 1000);
    if (c === 'auto') {
      for (let s = 0; s < Number(a); s++) {
        await p.mouse.click(1216, 650); await p.waitForTimeout(5000); spinNo++; await shot(`s${String(spinNo).padStart(3, '0')}`);
        if (await startVisible()) {
          bonus++; console.log('bonus splash at spin', spinNo); await p.waitForTimeout(1500); await shot(`b${bonus}-000-splash`); await p.mouse.click(640, 660);
          const t0 = Date.now(); let i = 1;
          while (Date.now() - t0 < 330000) {
            await p.mouse.click(1216, 650); await p.waitForTimeout(1200); await shot(`b${bonus}-${String(i++).padStart(3, '0')}`);
            await p.waitForTimeout(1200); await shot(`b${bonus}-${String(i++).padStart(3, '0')}`);
            if (await white(570, 668)) { await p.waitForTimeout(1500); await shot(`b${bonus}-${String(i++).padStart(3, '0')}-start`); await p.mouse.click(640, 660); console.log('START again at frame', i); }
          }
          break;
        }
      }
    }
    console.log('did', c, a || '', 'spins', spinNo);
  }
  await b.close();
})();
