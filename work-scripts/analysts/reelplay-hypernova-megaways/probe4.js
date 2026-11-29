const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  const cl = u => u.replace(/sessionid=([^&#]*)/gi, (m, v) => 'sessionid=<len' + v.length + (/^(demo|null|0*)$/i.test(v) ? ':' + v : '') + '>').replace(/([?&](token|session|sessionid|sid|key|auth|jwt|ticket|mgckey)=)[^&#]*/gi, '$1…').slice(0, 1500);
  const hosts = {};
  p.on('request', r => { try { const h = new URL(r.url()).host; hosts[h] = (hosts[h]||0)+1; } catch {} });
  p.on('requestfailed', r => { if (!/yandex|clarity|google|facebook|jivo/.test(r.url())) console.log('FAILED', cl(r.url()), r.failure()?.errorText); });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(4000);
  const [x, y] = process.argv[4].split(',').map(Number);
  await p.mouse.click(x, y);
  await p.waitForTimeout(45000);
  console.log('frames', p.frames().map(f => cl(f.url())));
  console.log('hosts', JSON.stringify(Object.entries(hosts).sort((a,b)=>b[1]-a[1]).slice(0,15)));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
