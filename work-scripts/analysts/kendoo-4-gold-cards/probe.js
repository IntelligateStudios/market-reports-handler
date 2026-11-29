// Open the demo, screenshot every 10 s to see how long loading takes, then press and screenshot.
const { chromium } = require('playwright');
(async()=>{ const [link,out]=process.argv.slice(2); const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1280,height:720},userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36'});
 const p=await ctx.newPage(); await p.goto(link); const t0=Date.now(); const s=()=>Math.round((Date.now()-t0)/1000);
 for(let i=0;i<9;i++){ await p.waitForTimeout(10000); await p.screenshot({path:`${out}/load-${String(s()).padStart(3,'0')}.png`}); }
 await p.mouse.click(640,360); await p.waitForTimeout(4000); await p.screenshot({path:`${out}/after-click.png`});
 await p.keyboard.press('Space'); await p.waitForTimeout(1500); await p.screenshot({path:`${out}/space-a.png`}); await p.waitForTimeout(4000); await p.screenshot({path:`${out}/space-b.png`});
 await b.close();})();
