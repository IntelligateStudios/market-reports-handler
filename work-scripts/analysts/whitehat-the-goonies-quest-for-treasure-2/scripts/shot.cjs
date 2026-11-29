const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
    await p.goto('file://' + process.argv[2], { waitUntil: 'load' });
    await p.waitForTimeout(1500);
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]);
    console.log(n, 'scroll', sw);
    await p.screenshot({ path: `${process.argv[3]}/report-${n}-top.png` });
    await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight * 0.3));
    await p.waitForTimeout(800);
    await p.screenshot({ path: `${process.argv[3]}/report-${n}-mid.png` });
  }
  await b.close();
})();
