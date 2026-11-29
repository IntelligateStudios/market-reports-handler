// Open the game through its Slotslaunch page, wait, log failed/odd requests, screenshot the frame.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1400, height: 1000 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const red = u => u.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt|ticket)=)[^&#]*/gi, '$1…').slice(0, 300);
  p.on('response', r => { const u = r.url(); if (/nyxop|sgaws/.test(u) && (r.status() >= 400 || /gdm|ogs-gl|config/.test(u))) console.log(r.status(), r.request().method(), red(u)); });
  p.on('requestfailed', r => { if (/nyxop|sgaws/.test(r.url())) console.log('FAILED', red(r.url()), r.failure()?.errorText); });
  await p.goto('https://slotslaunch.com/light-and-wonder/huff-n-even-more-puff-grand', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play', { timeout: 8000 });
  const el = await p.$('iframe.responsive-iframe');
  for (const t of [40, 30, 30]) { await p.waitForTimeout(t * 1000); await el.scrollIntoViewIfNeeded(); await p.screenshot({ path: `via-${Date.now()}.png`, timeout: 90000 }).catch(e => console.log('shot', e.message.slice(0, 80))); }
  await b.close();
})();
