// Open the demo, wait for the intro, press start, try the spin button, Space, the menu and the buy button; a frame after each.
const { chromium } = require('playwright');
(async()=>{ const [link,out]=process.argv.slice(2); const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1280,height:720},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=await ctx.newPage(); p.on('framenavigated',f=>{ if(f===p.mainFrame()) console.log('nav', f.url().replace(/token=[^&]*/,'token=…').slice(0,120)); });
 p.on('console',m=>{ if(m.type()==='error') console.log('err',m.text().slice(0,150)); });
 await p.goto(link); await p.waitForTimeout(100000); let n=0; const shot=async(l)=>{ await p.screenshot({path:`${out}/${String(++n).padStart(2,'0')}-${l}.png`}); };
 await shot('intro'); await p.mouse.click(640,600); await p.waitForTimeout(5000); await shot('main');
 await p.mouse.click(1194,390); await p.waitForTimeout(1200); await shot('spin-a'); await p.waitForTimeout(5000); await shot('spin-b');
 await p.mouse.click(1194,98); await p.waitForTimeout(2500); await shot('menu'); 
 await b.close();})();
