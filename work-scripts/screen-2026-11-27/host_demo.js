// Open a public demo host's game page, press its free-play button, wait, print frames (keys hidden), failed requests and a screenshot.
const { chromium } = require('playwright');
(async () => {
  const [url, waitMs, out] = process.argv.slice(2);
  const hide = u => u.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt|ticket)=)[^&#]*/gi, '$1…');
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const bad = [];
  p.on('response', r => { if (r.status() >= 400 && !/google|doubleclick|facebook|analytics/.test(r.url())) bad.push(r.status() + ' ' + hide(r.url()).slice(0, 140)); });
  const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  console.log('status', resp.status(), await p.title());
  await p.waitForTimeout(4000);
  const btns = await p.$$eval('button, a', els => els.map(e => (e.innerText || '').trim()).filter(t => /play|demo|free/i.test(t) && t.length < 40).slice(0, 12));
  console.log('buttons', JSON.stringify(btns));
  for (const sel of ['text=/^play for free$/i', 'text=/play (for )?free/i', 'text=/free play/i', 'text=/play demo/i', 'text=/^demo$/i', 'text=/try demo/i', '.play-button', 'button:has-text("Play")']) {
    const el = await p.$(sel);
    if (el) { try { await el.click({ timeout: 4000 }); console.log('clicked', sel); break; } catch (e) { console.log('click failed', sel); } }
  }
  await p.waitForTimeout(Number(waitMs));
  for (const pg of ctx.pages()) for (const f of pg.frames()) if (!/about:blank|google|doubleclick|youtube/.test(f.url())) console.log('frame', hide(f.url()).slice(0, 500));
  console.log('bad', JSON.stringify(bad.slice(0, 8)));
  const pages = ctx.pages(); await pages[pages.length - 1].screenshot({ path: out }).catch(() => {});
  await b.close();
})();
