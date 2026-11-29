const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const out=[];
  for (let i=0;i<2;i++){
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto('https://slotslaunch.com/playson/coin-strike-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 60000 });
  if(i==0) console.log('title', await p.title(), '| h1', await p.$eval('h1', e=>e.innerText).catch(()=>''));
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play');
  await p.waitForTimeout(15000);
  for (const f of p.frames()) { const u=f.url(); if(/launch\?/.test(u)){ const k=new URL(u).searchParams.get('key'); out.push(k); console.log('keylen',k.length,'shape',k.replace(/[a-z]/g,'a').replace(/[A-Z]/g,'A').replace(/[0-9]/g,'9')); } if(/games\.box/.test(u)) console.log('inner', u.replace(/([?&](?:key|token|session|sessionid|sid)=)[^&#]*/gi,'$1…').slice(0,500)); }
  await ctx.close(); }
  console.log('same', out[0]===out[1]);
  await b.close();
})();
