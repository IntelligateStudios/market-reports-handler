// Open the demo, log every game-server call with its time and the top-level keys of its answer, start when the intro shows, then watch.
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const [link,out]=process.argv.slice(2); const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1280,height:720},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=await ctx.newPage(); const t0=Date.now(); const s=()=>((Date.now()-t0)/1000).toFixed(1);
 p.on('response',async r=>{ const u=r.url(); if(/\/gs\/|\/log\//.test(u)){ let k=''; try{ const j=JSON.parse(await r.text()); k=Object.keys(j).join(',')+' '+JSON.stringify(j.status||j.error||j.command||'').slice(0,120);}catch(e){} let pd=''; try{pd=(r.request().postData()||'').slice(0,160).replace(/[0-9a-f]{24,}/g,'<id>').replace(/token":"[^"]*/,'token":"…')}catch(e){} console.log(s(), r.status(), u.replace(/[0-9a-f]{32}/,'<id>').split('betman-demo')[2], '|',pd,'|', k); }});
 await p.goto(link); let n=0; const shot=async(l)=>{ await p.screenshot({path:`${out}/${String(++n).padStart(2,'0')}-${s()}-${l}.png`}); };
 // wait for intro: text pixel near 640,667 light
 for(let i=0;i<60;i++){ await p.waitForTimeout(3000); const buf=await p.screenshot({clip:{x:60,y:90,width:4,height:4}}); const {PNG}={}; fs.writeFileSync(out+'/px.png',buf); const px=await p.evaluate(()=>0); 
   const c=require('child_process').execFileSync('python3',['-I','-c',"from PIL import Image;import sys;print(sum(Image.open(sys.argv[1]).convert('RGB').getpixel((1,1))))",out+'/px.png']).toString().trim(); if(Number(c)>250&&Number(c)<700){ console.log(s(),'intro up'); break; } }
 await p.waitForTimeout(1500); await p.mouse.click(640,600); console.log(s(),'start pressed');
 for(let i=0;i<8;i++){ await p.waitForTimeout(5000); await shot('watch'); }
 await p.mouse.click(1194,390); console.log(s(),'spin pressed'); await p.waitForTimeout(1200); await shot('spin-a'); await p.waitForTimeout(5000); await shot('spin-b');
 await p.mouse.click(1194,98); await p.waitForTimeout(2500); await shot('menu'); 
 await b.close();})();
