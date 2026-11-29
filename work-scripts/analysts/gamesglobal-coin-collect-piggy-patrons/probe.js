// Open a public demo page, press its play-for-free button if any, print frames and visible notices.
const { chromium } = require('playwright');
(async () => {
  const [url, shot, ...sels] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const hosts = {};
  p.on('request', r => { try { const h = new URL(r.url()).host; hosts[h] = (hosts[h]||0)+1; } catch {} });
  try {
    const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 });
    console.log('status', resp && resp.status(), p.url());
    await p.waitForTimeout(5000);
    const btns = await p.$$eval('button, a', els => els.map(e => (e.innerText||'').trim()).filter(t => /play|demo|free/i.test(t) && t.length < 60).slice(0, 15));
    console.log('buttons', JSON.stringify(btns));
    for (const sel of sels) {
      const el = await p.$(sel);
      if (el) { try { await el.click({ timeout: 5000 }); console.log('clicked', sel); break; } catch (e) { console.log('click failed', sel); } }
    }
    await p.waitForTimeout(30000);
    for (const f of p.frames()) {
      console.log('frame', f.url().replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1…').slice(0, 300));
      try { const t = (await f.evaluate(() => document.body ? document.body.innerText : '')).replace(/\s+/g, ' '); const m = t.match(/.{0,120}(not available|unavailable|restricted|your country|your region|forbidden|denied).{0,160}/i); if (m) console.log('  notice:', m[0]); } catch {}
    }
    console.log('hosts', JSON.stringify(Object.entries(hosts).sort((a,b)=>b[1]-a[1]).slice(0,15)));
    await p.screenshot({ path: shot }).catch(()=>{});
  } catch (e) { console.log('error', String(e).slice(0, 300)); }
  await b.close();
})();
