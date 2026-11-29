const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + process.argv[2]);
    await p.waitForTimeout(1500);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(n, 'scrollWidth', sw, 'viewport', w);
    await p.screenshot({ path: `${process.argv[3]}/report-${n}.png` });
    await p.evaluate(() => window.scrollTo(0, 2600)); await p.waitForTimeout(1200);
    await p.screenshot({ path: `${process.argv[3]}/report-${n}-2.png` });
    await p.close();
  }
  await b.close();
})();
