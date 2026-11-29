const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  const seen = new Set();
  p.on('request', (r) => {
    const u = r.url();
    if (/nyx/.test(u) && r.isNavigationRequest()) {
      const c = u.replace(/(sessionid|token|session|key)=[^&]+/gi, '$1=…');
      if (!seen.has(c)) { seen.add(c); console.log(c.slice(0, 400)); }
    }
  });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded' });
  await p.click('button.js-free-play').catch(() => {});
  await p.waitForTimeout(25000);
  await b.close();
})();
