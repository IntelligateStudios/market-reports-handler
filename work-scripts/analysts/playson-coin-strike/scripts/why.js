const { chromium } = require('playwright');
const hide=u=>u.replace(/([?&](?:key|token|session|sessionid|sid)=)[^&#]*/gi,'$1…');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const ext={};
  p.on('response', async r=>{ const u=r.url(); const m=u.split('?')[0].match(/\.([a-z0-9]+)$/i); const e=m?m[1]:'-'; ext[e]=(ext[e]||0)+1;
    if(r.status()>=400 || r.request().method()==='POST' || /country|geo|init|launch|config/i.test(u)) { let t=''; try{ t=(await r.text()).slice(0,260);}catch{} console.log(r.status(), r.request().method(), hide(u).slice(0,200), '|', t.replace(/\s+/g,' ').replace(/[A-Za-z0-9_-]{24,}/g,'<long>')); } });
  p.on('websocket', ws=>{ console.log('ws', hide(ws.url()).slice(0,200)); ws.on('framereceived', f=>console.log('ws<', String(f.payload).slice(0,300).replace(/[A-Za-z0-9_-]{24,}/g,'<long>'))); ws.on('framesent', f=>console.log('ws>', String(f.payload).slice(0,200).replace(/[A-Za-z0-9_-]{24,}/g,'<long>')));});
  await p.goto("https://xplatformwl-lrs.box-int-54f2g.com/launch?partner=playsonsite-prod&gameName=coin_strike&lang=en&wl=pl_gate", { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(30000);
  console.log(JSON.stringify(ext));
  for (const f of p.frames()) console.log('frame', hide(f.url()).slice(0,300));
  await b.close();
})();
