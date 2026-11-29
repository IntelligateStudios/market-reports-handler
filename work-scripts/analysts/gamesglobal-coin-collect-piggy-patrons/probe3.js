// Open the game's practice-play frame address alone; print every failed request, every non-2xx/3xx response and every non-asset call with a short body.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const mask = u => u.replace(/([?&](?:[a-z]*token[a-z]*|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1…').slice(0, 220);
  let n = 0; const hosts = {};
  p.on('request', r => { n++; try { const h = new URL(r.url()).host; hosts[h] = (hosts[h]||0)+1; } catch {} });
  p.on('requestfailed', r => console.log('FAILED', r.method(), mask(r.url()), r.failure() && r.failure().errorText));
  p.on('response', async r => { const u = r.url(); const s = r.status(); const t = r.request().resourceType();
    if (s >= 400 || ((t === 'xhr' || t === 'fetch') && !/\.(json|png|jpg|webp|atlas|mp3|ogg|m4a|js|css|woff2?)(\?|$)/.test(u))) { let body = ''; try { body = (await r.text()).slice(0, 300); } catch {} console.log('resp', s, r.request().method(), mask(u), '|', body.replace(/\s+/g, ' ').replace(/[A-Za-z0-9_\-]{40,}/g, '…')); } });
  p.on('websocket', ws => { console.log('ws', mask(ws.url())); ws.on('close', () => console.log('ws closed', mask(ws.url()))); ws.on('socketerror', e => console.log('ws error', e)); });
  p.on('console', m => { if (m.type() === 'error') console.log('console', m.text().slice(0, 200)); });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(Number(process.argv[4] || 75000));
  console.log('requests', n, JSON.stringify(hosts));
  console.log('text:', (await p.evaluate(() => document.body.innerText)).replace(/\s+/g, ' ').slice(0, 400));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
