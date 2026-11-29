const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const hosts = {};
  const red = u => u.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt|ticket)=)[^&#]*/gi, '$1…').slice(0, 700);
  p.on('request', r => { try { const h = new URL(r.url()).host; hosts[h] = (hosts[h]||0)+1; if (r.isNavigationRequest()) console.log('nav', red(r.url())); } catch {} });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play', { timeout: 8000 });
  await p.waitForTimeout(Number(process.argv[3]||45000));
  for (const f of p.frames()) console.log('frame', red(f.url()));
  console.log('hosts', JSON.stringify(Object.entries(hosts).sort((a,b)=>b[1]-a[1]).slice(0,20)));
  const el = await p.$('iframe.responsive-iframe'); await el.scrollIntoViewIfNeeded();
  await p.screenshot({ path: process.argv[4] });
  await b.close();
})();
