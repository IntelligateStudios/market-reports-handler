// Screenshots a local report.html (argv[2]) at 1280 and 390 wide into argv[3]; prints the page's scroll width.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
    await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
    console.log(n, await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, [...document.images].filter(i => i.complete && !i.naturalWidth && i.loading !== 'lazy').length]));
    await p.screenshot({ path: `${process.argv[3]}/report-${n}-top.png` });
    await p.evaluate(() => window.scrollTo(0, 2600)); await p.waitForTimeout(1200);
    await p.screenshot({ path: `${process.argv[3]}/report-${n}-mid.png` });
  }
  await b.close();
})();
