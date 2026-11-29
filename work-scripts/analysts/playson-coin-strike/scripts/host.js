const { chromium } = require('playwright');
const hide=u=>u.replace(/([?&](?:key|token|session|sessionid|sid|mgckey|jwt|auth)=)[^&#]*/gi,'$1…');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  p.on('response', r=>{ const u=r.url(); if(/connect\?|launch\?/.test(u)) console.log('resp', r.status(), hide(u).slice(0,220)); });
  const r = await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e=>console.log('goto', e.message));
  console.log('status', r && r.status(), await p.title());
  await p.waitForTimeout(4000);
  const btns = await p.$$eval('button, a', els => els.map(e => (e.innerText||'').trim()).filter(t => /play|demo|free|start/i.test(t) && t.length<40).slice(0, 14));
  console.log('buttons', JSON.stringify(btns));
  for (const sel of (process.argv[4]? [process.argv[4]]:[]).concat(['text=/start the game/i','text=/play (for )?free/i', 'text=/free play/i', 'text=/play demo/i','text=/^demo$/i', '.play-button', '#play-button'])) {
    const el = await p.$(sel);
    if (el) { try { await el.click({ timeout: 4000 }); console.log('clicked', sel); break; } catch (e) { console.log('click failed', sel); } }
  }
  await p.waitForTimeout(25000);
  for (const f of p.frames()) console.log('frame', hide(f.url()).slice(0, 300));
  await p.screenshot({ path: process.argv[3] }).catch(()=>{});
  await b.close();
})();
