// Opens the public Mainline Riches Hold And Win demo at 1280x720 with the browser's own name and does what lines appended to
// <out>/cmd.txt say: click x,y | shot name | wait seconds | wheel dy | auto N [waitSeconds] (press spin N times, one
// frame per press; when the white START box of a bonus splash shows, save it and press it) | quit.
// Writes PNG frames to <out> and a line per command to stdout. Reads nothing else.
const { chromium } = require('playwright'); const fs = require('fs'); const zlib = require('zlib');
(async () => {
  const out = process.argv[2]; const cmdFile = out + '/cmd.txt'; if (!fs.existsSync(cmdFile)) fs.writeFileSync(cmdFile, '');
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  const px = async (x, y) => { const buf = await p.screenshot({ clip: { x, y, width: 1, height: 1 } }); let o = 8, idat = []; while (o < buf.length) { const len = buf.readUInt32BE(o), type = buf.toString('ascii', o + 4, o + 8); if (type === 'IDAT') idat.push(buf.subarray(o + 8, o + 8 + len)); o += 12 + len; } const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; };
  const white = async (x, y) => (await px(x, y)).every((v) => v > 244);
  const startVisible = async () => ((await white(575, 656)) && (await white(705, 656)) ? 656 : 0);
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/mainline-riches-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  for (let i = 0; i < 90 && !(await startVisible()); i++) await p.waitForTimeout(2000);
  await p.waitForTimeout(3000); await shot('00-intro'); await p.mouse.click(640, 654); console.log('started');
  for (let i = 0; i < 8; i++) { await p.waitForTimeout(1500); await shot(`01-open-${i}`); }
  let done = 0, spinNo = 0, bonus = 0;
  for (;;) {
    const lines = fs.readFileSync(cmdFile, 'utf8').split('\n').filter(Boolean);
    if (done >= lines.length) { await p.waitForTimeout(1000); continue; }
    const [c, a, a2] = lines[done++].split(' ');
    if (c === 'quit') break;
    if (c === 'click') { const [x, y] = a.split(',').map(Number); await p.mouse.click(x, y); }
    if (c === 'shot') await shot(a);
    if (c === 'wait') await p.waitForTimeout(Number(a) * 1000);
    if (c === 'wheel') { await p.mouse.move(640, 400); await p.mouse.wheel(0, Number(a)); }
    if (c === 'auto') {
      for (let s = 0; s < Number(a); s++) {
        await p.mouse.click(1216, 650); await p.waitForTimeout(Number(a2 || 4.5) * 1000); spinNo++; await shot(`s${String(spinNo).padStart(3, '0')}`);
        const y = await startVisible();
        if (y) { bonus++; console.log('START box at spin', spinNo, 'y', y); await p.waitForTimeout(1200); await shot(`b${bonus}-splash-after-s${String(spinNo).padStart(3, '0')}`); await p.mouse.click(640, y); await p.waitForTimeout(2500); await shot(`b${bonus}-after-start-1`); await p.waitForTimeout(2500); await shot(`b${bonus}-after-start-2`); }
      }
    }
    console.log('did', c, a || '', 'spins', spinNo);
  }
  await b.close();
})();
