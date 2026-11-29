const { chromium } = require('playwright');
const link = process.argv[2], out = process.argv[3];
const steps = JSON.parse(process.argv[4]);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(40000);
  await p.mouse.click(1120, 210);
  await p.waitForTimeout(2500);
  let i = 0;
  for (const [x, y, w] of steps) {
    await p.mouse.click(x, y);
    await p.waitForTimeout(w || 2500);
    await p.screenshot({ path: `${out}/m${String(++i).padStart(2, '0')}.png` });
  }
  await b.close();
})();
