// Open the VegasSlotsOnline page, press Play for Free, then print the game frame's full address (secrets masked), its text and failed responses.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const mask = u => u.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt|[a-z]*token[a-z]*)=)[^&#]*/gi, '$1…');
  p.on('response', async r => { const u = r.url(); if (/gameassists|gcontent/.test(u) && (r.status() >= 400 || /api3/.test(u))) { let body = ''; try { body = (await r.text()).slice(0, 400); } catch {} console.log('resp', r.status(), mask(u).slice(0, 200), body.replace(/\s+/g, ' ')); } });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(5000);
  await p.click('text=/play for free/i', { timeout: 8000 }).catch(e => console.log('click failed'));
  await p.waitForTimeout(Number(process.argv[4] || 60000));
  for (const f of p.frames()) {
    if (!/gameassists/.test(f.url())) continue;
    console.log('frame', mask(f.url()));
    try { console.log('  text:', (await f.evaluate(() => document.body.innerText)).replace(/\s+/g, ' ').slice(0, 600)); } catch (e) { console.log('  no text'); }
  }
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
