// Opens the demo, enters the game, presses the given points in turn with a screenshot after each.
// node info.js <out dir> "x,y x,y ..." [wheel steps after last]
const { chromium } = require('playwright');
const [out, pts, wheel] = [process.argv[2], process.argv[3], Number(process.argv[4] || 0)];
const LINK = 'https://demo.playzido.com/?language=en&ccy=GBP&mode=demoplay&host=demo-host&game=jewelboomxxxrtp94&variant=standard';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto(LINK, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(60000);
  await p.mouse.click(810, 365); await p.waitForTimeout(3000);
  await p.mouse.click(640, 500); await p.waitForTimeout(9000);
  let i = 0;
  for (const pt of pts.trim().split(/\s+/)) {
    const [x, y] = pt.split(',').map(Number);
    await p.mouse.click(x, y); await p.waitForTimeout(6000);
    await p.screenshot({ path: `${out}/c${i++}.png` });
  }
  for (let k = 0; k < wheel; k++) {
    await p.mouse.move(640, 400); await p.mouse.wheel(0, 500); await p.waitForTimeout(3500);
    await p.screenshot({ path: `${out}/w${k}.png` });
  }
  console.log('frames', p.frames().length, await p.evaluate(() => document.body.innerText.slice(0, 300)));
  await b.close();
})();
