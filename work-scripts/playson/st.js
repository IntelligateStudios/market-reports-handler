const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  for (const u of process.argv.slice(2)) { const r = await p.goto(u, { waitUntil: 'domcontentloaded' }).catch(() => null); console.log(r ? r.status() : 'x', u, (await p.title()).slice(0, 60)); }
  await b.close();
})();
