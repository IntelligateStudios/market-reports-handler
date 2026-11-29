const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
    await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
    await p.screenshot({ path: `${process.argv[3]}/report-${n}.png` });
    const H = await p.evaluate(() => [document.documentElement.scrollHeight, document.documentElement.scrollWidth]);
    await p.evaluate((y) => window.scrollTo(0, y), Math.floor(H[0] * 0.3)); await p.waitForTimeout(800);
    await p.screenshot({ path: `${process.argv[3]}/report-${n}-2.png` });
    console.log(n, H);
  }
  await b.close();
})();
