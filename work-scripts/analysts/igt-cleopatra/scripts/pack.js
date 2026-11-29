const { chromium } = require('playwright');
const [link, w, h, ua] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const o = { viewport: { width: +w, height: +h } }; if (ua) o.userAgent = ua;
  const p = await (await b.newContext(o)).newPage();
  p.on('request', r => { const u = r.url(); if (/assetPacks\/\w+\.json|launcher\.html|splash\.html/.test(u)) console.log(w, h, !!ua, u.replace(/;IGTGSRID=[^/?]*/, '').slice(0, 200)); });
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(25000);
  await b.close();
})();
