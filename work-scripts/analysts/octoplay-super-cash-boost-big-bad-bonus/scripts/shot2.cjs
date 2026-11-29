// Screenshots one part of a local HTML file after scrolling to it, so lazy pictures load. Args: file, out file, width, element id or y.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: Number(process.argv[4]), height: 1500 } })).newPage();
  await p.goto('file://' + process.argv[2]); await p.evaluate((y) => window.scrollTo(0, Number(y)), process.argv[5]); await p.waitForTimeout(2500);
  await p.screenshot({ path: process.argv[3], type: 'jpeg', quality: 75 }); await b.close(); })();
