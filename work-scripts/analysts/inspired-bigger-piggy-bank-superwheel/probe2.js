const { chromium } = require('playwright');
(async () => {
  const [w,h] = process.argv[3].split('x').map(Number);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: w, height: h }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const seen = new Set();
  p.on('request', r => { const m = r.url().match(/@([\d.]+x)\./); if (m) seen.add(m[1]); if (/\.mp4|\.webm/.test(r.url())) console.log('video', r.url().split('/').pop()); });
  await p.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 }).catch(e=>console.log(e.message));
  await p.waitForTimeout(30000);
  console.log(process.argv[3], [...seen]);
  await b.close();
})();
