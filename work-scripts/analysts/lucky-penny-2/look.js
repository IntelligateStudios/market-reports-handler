const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desk'], [390, 844, 'phone']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + process.argv[2], { waitUntil: 'load' });
    await p.waitForTimeout(1500);
    console.log(n, 'scrollWidth', await p.evaluate(() => document.documentElement.scrollWidth), 'height', await p.evaluate(() => document.documentElement.scrollHeight));
    await p.screenshot({ path: `${process.argv[3]}/${n}.png` });
    await p.close();
  }
  await b.close();
})();
