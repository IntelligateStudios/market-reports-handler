const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2], n = Number(process.argv[3]||8);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const clean = (s) => s.replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1…');
  p.on('framenavigated', f => console.log('NAV', clean(f.url()).slice(0,330)));
  p.on('websocket', ws => { console.log('WS', clean(ws.url()).slice(0,150)); ws.on('close', () => console.log('WS closed')); });
  p.on('response', r => { if (r.status()>=400) console.log('HTTP', r.status(), clean(r.url()).slice(0,160)); });
  await p.goto('https://slotslaunch.com/ags/money-stacks', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play');
  for (let i = 0; i < n; i++) { await p.waitForTimeout(20000); await p.screenshot({ path: `${out}/p${String(i).padStart(2,'0')}.png` }); console.log('shot', i); }
  await b.close();
})();
