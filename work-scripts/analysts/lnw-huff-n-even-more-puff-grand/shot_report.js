// Screenshot a local report.html at desktop and phone width (offline).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [name, w, h] of [['desktop', 1280, 900], ['phone', 390, 800]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, offline: true });
    const p = await ctx.newPage();
    await p.goto('file://' + process.argv[2]);
    await p.waitForTimeout(1500);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(name, 'scrollWidth', sw, 'viewport', w);
    await p.screenshot({ path: `report-${name}.png` });
    await p.evaluate(() => window.scrollTo(0, 2600)); await p.waitForTimeout(500);
    await p.screenshot({ path: `report-${name}-2.png` });
    await ctx.close();
  }
  await b.close();
})();
