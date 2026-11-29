const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  const cl = u => u.replace(/([?&](token|session|key|jwt|ticket)=)[^&]*/gi, '$1…').slice(0, 200);
  p.on('response', async r => { const u = r.url(); if (/relaxg|cloudfront|reelplay/.test(u)) { let t=''; try { if (/relaxg/.test(u)) t = (await r.text()).slice(0,300);} catch(e){} console.log(r.status(), r.request().method(), cl(u), JSON.stringify(r.headers()).slice(0,300), t); } });
  p.on('requestfailed', r => console.log('FAILED', r.method(), cl(r.url()), r.failure()?.errorText));
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(4000);
  await p.locator('text=/free play/i').first().click().catch(e => console.log('click', e.message));
  await p.waitForTimeout(40000);
  console.log('frames', p.frames().map(f => cl(f.url())));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
