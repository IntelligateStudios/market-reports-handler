const { chromium } = require('playwright');
const red = (u) => u.replace(/([?&](?:params|mgckey|token|session|sessionid|sid|key|auth|jwt|ticket)=)[^&#]*/gi, '$1…').slice(0, 300);
(async () => {
  const [url, out, wait] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  try {
    const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    console.log('status', resp && resp.status());
    await p.waitForTimeout(4000);
    const btns = await p.$$eval('button, a', els => els.map(e => (e.innerText||'').trim()).filter(t => /play|demo|free|18|age/i.test(t) && t.length < 40).slice(0, 15));
    console.log('buttons', JSON.stringify(btns));
    for (const sel of ['text=/play (for )?free/i', 'text=/free play/i', 'text=/play demo/i', 'text=/^demo$/i', 'text=/try (the )?demo/i']) {
      const el = await p.$(sel);
      if (el) { try { await el.click({ timeout: 4000 }); console.log('clicked', sel); break; } catch (e) { console.log('click failed', sel); } }
    }
    await p.waitForTimeout(Number(wait || 25000));
    for (const f of p.frames()) console.log('frame', red(f.url()));
  } catch (e) { console.log('error', String(e).slice(0, 200)); }
  await p.screenshot({ path: out }).catch(()=>{});
  await b.close();
})();
