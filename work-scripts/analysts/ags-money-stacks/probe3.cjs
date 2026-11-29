const { chromium } = require('playwright');
(async () => {
  const url = process.argv[2], out = process.argv[3], n = Number(process.argv[4]||8);
  const b = await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const clean = (s) => s.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1…');
  p.on('console', m => { if (m.type()==='error') console.log('ERR', clean(m.text()).slice(0,200)); });
  p.on('websocket', ws => { console.log('WS', clean(ws.url()).slice(0,150)); ws.on('framereceived', d => { const t=String(d.payload); if(!/token|session/i.test(t)) console.log('WSRX', t.slice(0,160)); else console.log('WSRX (has key) len', t.length); }); ws.on('close', () => console.log('WS closed')); });
  p.on('requestfailed', r => console.log('FAIL', clean(r.url()).slice(0,140), r.failure()&&r.failure().errorText));
  p.on('response', r => { const u=clean(r.url()); if (r.status()>=400 || /sound|\.mp3|\.webm|\.ogg|\.js(\?|$)/.test(u)) console.log('RESP', r.status(), u.slice(-110)); });
  p.on('console', m => { if (m.type()!=='error') console.log('LOG', clean(m.text()).slice(0,160)); });
  p.on('pageerror', e => console.log('PAGEERR', String(e).slice(0,200)));
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  for (let i = 0; i < n; i++) { await p.waitForTimeout(20000); await p.screenshot({ path: `${out}/p${String(i).padStart(2,'0')}.png` }); console.log('shot', i); }
  for (const f of p.frames()) console.log('frame', clean(f.url()).slice(0, 200));
  await b.close();
})();
