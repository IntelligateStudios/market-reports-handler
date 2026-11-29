// Opens the run's report.html from disk at desktop and phone width and saves a screenshot of each; prints page width.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
 for (const [w, h, n] of [[1280, 900, 'desk'], [390, 800, 'phone']]) { const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage(); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
  console.log(n, await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight])); await p.screenshot({ path: process.argv[3] + '/report-' + n + '.png' }); await p.mouse.wheel(0, 2600); await p.waitForTimeout(800); await p.screenshot({ path: process.argv[3] + '/report-' + n + '2.png' }); }
 await b.close(); })();
