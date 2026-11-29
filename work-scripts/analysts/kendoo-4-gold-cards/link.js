// Press Free Play on the Slotslaunch page and print the Kendoo frame's address (held in memory by the caller, never written).
const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1280,height:800},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=await ctx.newPage(); await p.goto(process.argv[2],{waitUntil:'domcontentloaded'}); await p.waitForTimeout(3000);
 await p.click('button.js-free-play'); let u='';
 for(let i=0;i<30&&!u;i++){ await p.waitForTimeout(1000); for(const f of p.frames()) if(/kendoo\.pro/.test(f.url())) u=f.url(); }
 console.log(u); await b.close();})();
