const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const [f, out] = process.argv.slice(2);
  for (const [n, w, h] of [['desk', 1280, 900], ['phone', 390, 844]]) { const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage(); await p.goto('file://' + f); await p.waitForTimeout(1500);
    await p.screenshot({ path: `${out}/rep-${n}-top.png` }); const H = await p.evaluate(() => document.documentElement.scrollHeight); console.log(n, H, await p.evaluate(() => document.documentElement.scrollWidth));
    await p.evaluate((y) => window.scrollTo(0, y), Math.floor(H * 0.3)); await p.waitForTimeout(800); await p.screenshot({ path: `${out}/rep-${n}-mid.png` }); }
  await b.close(); })();
