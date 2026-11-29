const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w,h,n] of [[1280,900,'desk'],[390,844,'phone']]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
    await p.goto('file://' + process.argv[2] + '/report.html'); await p.waitForTimeout(2500);
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, [...document.images].filter(i=>i.complete&&!i.naturalWidth).length, document.images.length]);
    console.log(n, sw);
    await p.screenshot({ path: `${process.argv[3]}/look-${n}.png` });
    await p.evaluate(() => window.scrollTo(0, 2600)); await p.waitForTimeout(1500);
    await p.screenshot({ path: `${process.argv[3]}/look-${n}-2.png` });
  }
  await b.close();
})();
