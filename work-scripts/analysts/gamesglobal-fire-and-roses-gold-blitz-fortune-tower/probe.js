const { chromium } = require('playwright');
(async () => {
  const [url, shot, ...clicks] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => console.log('goto', e.message));
  console.log('status', resp && resp.status(), p.url());
  await p.waitForTimeout(5000);
  console.log('buttons', JSON.stringify(await p.$$eval('button, a', els => els.map(e => (e.innerText||'').trim()).filter(t => /play|demo|free|prova|gratis|accept|agree|yes|18/i.test(t) && t.length < 40).slice(0, 20))));
  for (const sel of clicks) { const el = await p.$(sel); if (el) { try { await el.click({ timeout: 4000 }); console.log('clicked', sel); await p.waitForTimeout(3000);} catch (e) { console.log('click failed', sel); } } else console.log('none', sel); }
  await p.waitForTimeout(20000);
  const red = u => u.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1…').slice(0, 600);
  for (const f of p.frames()) console.log('frame', red(f.url()));
  console.log('iframes', JSON.stringify(await p.$$eval('iframe', els => els.map(e => e.src || e.getAttribute('data-src'))).then(a => a.map(x => red(x || '')))));
  await p.screenshot({ path: shot }).catch(()=>{});
  await b.close();
})();
