// Measure the demo's frame rate at a given viewport: counts requestAnimationFrame ticks in the game frame.
const { chromium } = require('playwright');
(async () => {
  const [w, h] = process.argv[3].split('x').map(Number);
  const b = await chromium.launch({ args: process.argv.slice(4) });
  const ctx = await b.newContext({ viewport: { width: w, height: h }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  let n = 0; p.on('response', () => n++);
  await p.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 });
  for (let i = 0; i < 4; i++) {
    await p.waitForTimeout(15000);
    const f = p.frames().find(f => /hnempgrand\/index/.test(f.url()));
    if (!f) { console.log('no game frame yet'); continue; }
    const c = await f.evaluate(() => new Promise(res => { let k = 0; const t = performance.now(); const tick = () => { k++; if (performance.now() - t > 8000) res([k, document.querySelector('canvas')?.width, document.querySelector('canvas')?.height]); else requestAnimationFrame(tick); }; requestAnimationFrame(tick); })).catch(e => 'err ' + e.message.slice(0, 80));
    console.log(process.argv[3], 'frames in 8s, canvas:', JSON.stringify(c), 'responses', n);
  }
  await b.close();
})();
