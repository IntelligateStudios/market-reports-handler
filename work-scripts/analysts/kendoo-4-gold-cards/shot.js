// Screenshot the local report at desktop and phone width.
const { chromium } = require('playwright');
(async()=>{ const [file,out]=process.argv.slice(2); const b=await chromium.launch();
 for(const [n,w,h] of [['desktop',1280,900],['phone',390,844]]){ const p=await (await b.newContext({viewport:{width:w,height:h}})).newPage(); await p.goto('file://'+file); await p.waitForTimeout(4000);
  await p.screenshot({path:`${out}/report-${n}-top.png`}); const H=await p.evaluate(()=>document.documentElement.scrollHeight); console.log(n,'height',H,'scrollWidth',await p.evaluate(()=>document.documentElement.scrollWidth));
  await p.evaluate(h=>window.scrollTo(0,h*0.25),H); await p.waitForTimeout(1500); await p.screenshot({path:`${out}/report-${n}-mid.png`});
  await p.evaluate(h=>window.scrollTo(0,h*0.6),H); await p.waitForTimeout(1500); await p.screenshot({path:`${out}/report-${n}-low.png`}); }
 await b.close();})();
