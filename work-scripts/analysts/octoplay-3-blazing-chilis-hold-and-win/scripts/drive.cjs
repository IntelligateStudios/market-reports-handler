// Opens the public demo of 3 Blazing Chilis Hold And Win at 1280x720 (the browser's own name), presses START, then obeys command files
// dropped into the folder given as argument 3 (read in name order, deleted when done): lines "click x y", "shot name", "wait ms",
// "spins n prefix" (press spin, one frame each, pressing a splash START when it shows), "quit". Frames go to the folder of argument 2.
const { chromium } = require('playwright'); const zlib = require('zlib'); const fs = require('fs');
(async () => {
  const out = process.argv[2], cmd = process.argv[3];
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 92 });
  const px = async (x, y) => { const buf = await p.screenshot({ clip: { x, y, width: 1, height: 1 } }); let o = 8, idat = []; while (o < buf.length) { const len = buf.readUInt32BE(o), type = buf.toString('ascii', o + 4, o + 8); if (type === 'IDAT') idat.push(buf.subarray(o + 8, o + 8 + len)); o += 12 + len; } const d = zlib.inflateSync(Buffer.concat(idat)); return [d[1], d[2], d[3]]; };
  const white = async (x, y) => (await px(x, y)).every((v) => v > 240);
  const startVisible = async () => (await white(575, 656)) && (await white(705, 656));
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/3-blazing-chilis-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  for (let i = 0; i < 90 && !(await startVisible()); i++) await p.waitForTimeout(2000);
  await p.waitForTimeout(3000); await p.mouse.click(640, 654); console.log('started'); await p.waitForTimeout(40000); await shot('00-base'); console.log('ready');
  for (;;) {
    const files = fs.readdirSync(cmd).sort(); if (!files.length) { await p.waitForTimeout(1000); continue; }
    const f = `${cmd}/${files[0]}`; const lines = fs.readFileSync(f, 'utf8').split('\n').filter(Boolean); fs.unlinkSync(f);
    for (const l of lines) { const a = l.split(' ');
      if (a[0] === 'click') await p.mouse.click(+a[1], +a[2]);
      if (a[0] === 'shot') await shot(a[1]);
      if (a[0] === 'wait') await p.waitForTimeout(+a[1]);
      if (a[0] === 'spins') for (let i = 1; i <= +a[1]; i++) { await p.mouse.click(1216, 650); await p.waitForTimeout(1800); await shot(`${a[2]}-${String(i).padStart(3, '0')}`); if (await startVisible()) { await p.mouse.click(640, 656); console.log('START pressed', a[2], i); } }
      if (a[0] === 'quit') { await b.close(); console.log('quit'); return; }
      console.log('did', l); }
  }
})();
