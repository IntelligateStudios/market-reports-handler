const { chromium } = require('playwright');
const [file, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 1800, 'desktop'], [390, 1800, 'phone']]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
    await p.goto('file://' + file); await p.waitForTimeout(2500);
    await p.screenshot({ path: `${out}/report-${n}.png` });
    const info = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, sh: document.documentElement.scrollHeight, broken: [...document.images].filter(i => i.complete && !i.naturalWidth).length, imgs: document.images.length }));
    console.log(n, JSON.stringify(info));
    await p.evaluate(() => window.scrollTo(0, 5200)); await p.waitForTimeout(1500);
    await p.screenshot({ path: `${out}/report-${n}-2.png` });
    await p.close();
  }
  await b.close();
})();
