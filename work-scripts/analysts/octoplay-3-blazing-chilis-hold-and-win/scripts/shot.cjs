// Screenshots a local HTML file at two widths. Args: file, out prefix.
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
  for (const [w, h, n] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) { const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage(); await p.goto('file://' + process.argv[2]); await p.waitForTimeout(1500);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth); console.log(n, 'scrollWidth', sw, 'height', await p.evaluate(() => document.documentElement.scrollHeight));
    await p.screenshot({ path: process.argv[3] + n + '.jpg', type: 'jpeg', quality: 70, fullPage: true }); }
  await b.close(); })();
