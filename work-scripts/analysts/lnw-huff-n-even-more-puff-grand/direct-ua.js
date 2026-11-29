// Open the provider's demo link directly; log game-server traffic and take timed screenshots.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const t0 = Date.now(); const T = () => ((Date.now() - t0) / 1000).toFixed(0).padStart(3);
  p.on('response', async r => { const u = r.url(); if (/gdm|sgaws/.test(u)) { let body = ''; try { body = (await r.text()).slice(0, 200).replace(/sessionid[^,&<]*/gi, 'sessionid…'); } catch {} console.log(T(), r.status(), r.request().method(), u.split('?')[0], '|', body.replace(/\s+/g, ' ')); } else if (r.status() >= 400) console.log(T(), r.status(), u.split('?')[0]); });
  p.on('requestfailed', r => console.log(T(), 'FAILED', r.url().split('?')[0], r.failure()?.errorText));
  p.on('console', m => { if (m.type() === 'error') console.log(T(), 'console', m.text().slice(0, 160)); });
  await p.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 });
  for (let i = 1; i <= 2; i++) { await p.waitForTimeout(25000); await p.screenshot({ path: `directua-${i}.png`, timeout: 120000 }).catch(e => console.log('shot', e.message.slice(0, 60))); console.log(T(), 'shot', i); }
  await b.close();
})();
