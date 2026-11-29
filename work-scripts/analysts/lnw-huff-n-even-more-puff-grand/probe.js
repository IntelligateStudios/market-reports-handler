const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const hosts = {};
  p.on('request', r => { try { const h = new URL(r.url()).host; hosts[h] = (hosts[h]||0)+1; } catch {} });
  const resp = await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000, referer: 'https://slotslaunch.com/light-and-wonder/huff-n-even-more-puff-grand' });
  console.log('status', resp.status());
  await p.waitForTimeout(Number(process.argv[3]||40000));
  const red = u => u.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt|ticket)=)[^&#]*/gi, '$1…').slice(0, 600);
  console.log('url', red(p.url()));
  for (const f of p.frames()) console.log('frame', red(f.url()));
  console.log('hosts', JSON.stringify(Object.entries(hosts).sort((a,b)=>b[1]-a[1]).slice(0,15)));
  await p.screenshot({ path: process.argv[4] });
  await b.close();
})();
