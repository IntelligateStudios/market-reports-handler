const { chromium } = require('playwright');
(async () => {
  const url = process.argv[2], out = process.argv[3], n = Number(process.argv[4]||8);
  const b = await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const clean = (s) => s.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1…');
  p.on('console', m => { if (m.type()==='error') console.log('ERR', clean(m.text()).slice(0,200)); });
  p.on('websocket', ws => { console.log('WS', clean(ws.url()).slice(0,150)); ws.on('close', () => console.log('WS closed')); });
  p.on('pageerror', e => console.log('PAGEERR', String(e).slice(0,200)));
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  for (let i = 0; i < n; i++) { await p.waitForTimeout(20000); await p.screenshot({ path: `${out}/p${String(i).padStart(2,'0')}.png` }); console.log('shot', i); }
  for (const f of p.frames()) console.log('frame', clean(f.url()).slice(0, 200));
  await b.close();
})();
