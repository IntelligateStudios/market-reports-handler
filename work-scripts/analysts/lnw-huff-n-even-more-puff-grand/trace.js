// Trace every request of the demo with its time, status and size for N seconds.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const t0 = Date.now(); const T = () => ((Date.now() - t0) / 1000).toFixed(1).padStart(6);
  const short = u => u.split('?')[0].replace('https://ogs-cdn-usnj.nyxop.net/html5/hnempgrand/', '');
  p.on('request', r => console.log(T(), '>', short(r.url())));
  p.on('requestfinished', async r => { const s = await r.sizes().catch(() => null); console.log(T(), '<', (await r.response())?.status(), s?.responseBodySize, short(r.url())); });
  p.on('requestfailed', r => console.log(T(), 'X', short(r.url()), r.failure()?.errorText));
  p.on('console', m => console.log(T(), 'console', m.type(), m.text().slice(0, 200)));
  p.on('pageerror', e => console.log(T(), 'pageerror', e.message.slice(0, 200)));
  await p.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 });
  await p.waitForTimeout(Number(process.argv[3]) * 1000);
  await b.close();
})();
