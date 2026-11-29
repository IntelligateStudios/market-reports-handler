const { chromium } = require('playwright');
const hide = u => u.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1…');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  let n = 0; const bad = [];
  p.on('request', () => n++);
  p.on('response', r => { if (r.status() >= 400 && !/vegasslotsonline|google|doubleclick/.test(r.url())) bad.push(r.status() + ' ' + hide(r.url()).slice(0, 200)); });
  p.on('requestfailed', r => { if (!/vegasslotsonline|google|doubleclick/.test(r.url())) bad.push('FAILED ' + (r.failure()||{}).errorText + ' ' + hide(r.url()).slice(0, 200)); });
  const resp = await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 90000 });
  console.log('status', resp.status(), 'title', await p.title());
  console.log('h1', await p.$eval('h1', e => e.innerText).catch(() => ''));
  await p.waitForTimeout(4000);
  const btns = await p.$$eval('button, a', els => els.map(e => (e.innerText||'').trim()).filter(t => /play|demo|free/i.test(t) && t.length < 40).slice(0, 15));
  console.log('buttons', JSON.stringify(btns));
  for (const sel of ['text=/^play for free$/i', 'text=/play for free/i', 'text=/free play/i', 'text=/play demo/i']) {
    const el = await p.$(sel);
    if (el) { try { await el.click({ timeout: 5000 }); console.log('clicked', sel); break; } catch (e) { console.log('click failed', sel, e.message.slice(0, 100)); } }
  }
  const before = n;
  for (const t of [30000, 30000, 20000]) {
    await p.waitForTimeout(t);
    for (const f of p.frames()) { if (f === p.mainFrame()) continue; const u = f.url(); if (/google|doubleclick|about:blank|recaptcha/.test(u) || !u) continue;
      const txt = await f.evaluate(() => document.body ? document.body.innerText.slice(0, 300) : '').catch(() => '?');
      console.log('frame', hide(u).slice(0, 900), '| text:', JSON.stringify(txt)); }
    console.log('--- requests so far', n);
  }
  console.log('bad', JSON.stringify(bad, null, 1));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
