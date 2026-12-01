const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desk'], [390, 844, 'phone']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file:///home/user/intelligatestudios/market-reports-handler/site/index.html#excel-list-games');
    await p.waitForTimeout(800);
    const r = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, imgs: [...document.querySelectorAll('img')].filter(i => i.offsetParent && i.complete && i.naturalWidth > 0).length }));
    console.log(n, JSON.stringify(r));
    await p.screenshot({ path: `${process.argv[2]}/page-${n}.png` });
  }
  await b.close();
})();
