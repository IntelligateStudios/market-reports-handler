// Press Free Play twice (two contexts) and print only the length and a hash of the token, never the token.
const { chromium } = require('playwright'); const crypto=require('crypto');
(async()=>{ const b=await chromium.launch();
for(let i=0;i<2;i++){ const ctx=await b.newContext({viewport:{width:1280,height:800},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=await ctx.newPage(); const chain=[];
 p.on('request',r=>{const u=r.url(); if(/slotslaunch\.com\/(game|api)|kendoo/.test(u)&&r.resourceType()!=='image'&&!/static\.kendoo/.test(u)) chain.push(r.method()+' '+u.replace(/([?&](?:token|session|sessionid|sid|key)=)[^&#]*/gi,'$1…').slice(0,200));});
 await p.goto('https://slotslaunch.com/kendoo/4-gold-carts',{waitUntil:'domcontentloaded'}); await p.waitForTimeout(3000);
 await p.click('button.js-free-play'); await p.waitForTimeout(15000);
 for(const f of p.frames()){ const m=f.url().match(/[?&]token=([^&#]*)/); if(m) console.log('token len',m[1].length,'sha',crypto.createHash('sha256').update(m[1]).digest('hex').slice(0,10),'shape',m[1].replace(/[a-z]/g,'a').replace(/[A-Z]/g,'A').replace(/[0-9]/g,'9').slice(0,60)); }
 console.log(chain.slice(0,15).join('\n')); await ctx.close(); }
await b.close();})();
