const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desk'], [390, 844, 'phone']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + file); await p.waitForTimeout(1500);
    await p.screenshot({ path: `${out}/${n}-top.png` });
    const sw = await p.evaluate(() => document.documentElement.scrollWidth); console.log(n, 'scrollWidth', sw);
    await p.evaluate(() => window.scrollTo(0, document.body.scrollHeight * 0.4)); await p.waitForTimeout(800);
    await p.screenshot({ path: `${out}/${n}-mid.png` });
  }
  await b.close();
})();
