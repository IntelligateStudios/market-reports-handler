const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w,h,n] of [[1280,800,'desk'],[390,844,'phone']]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
    await p.goto('file:///home/user/Games-AI-art/runs/2026-11-27-1510-octoplay-mainline-riches-hold-and-win/report.html');
    await p.waitForTimeout(1500);
    const sw = await p.evaluate(() => [document.documentElement.scrollWidth, innerWidth, [...document.images].filter(i=>i.complete&&i.naturalWidth===0).length, document.images.length]);
    console.log(n, sw);
    await p.screenshot({ path: n + '.png' });
  }
  await b.close();
})();
