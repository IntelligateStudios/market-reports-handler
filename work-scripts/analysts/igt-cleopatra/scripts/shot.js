const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
 for (const [w, n] of [[1280, 'desk'], [390, 'phone']]) { const p = await (await b.newContext({ viewport: { width: w, height: 900 } })).newPage(); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight]); console.log(n, sw);
  await p.screenshot({ path: `${process.argv[3]}/${n}-top.png` }); await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight * 0.45)); await p.waitForTimeout(800); await p.screenshot({ path: `${process.argv[3]}/${n}-mid.png` }); }
 await b.close(); })();
