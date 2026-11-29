const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto(process.argv[2],{waitUntil:'domcontentloaded'});await p.waitForTimeout(3000);const el=await p.$('text=/free play/i');if(el)await el.click();await p.waitForTimeout(20000);for(const f of p.frames())console.log('FRAME',f.url());await b.close();})();
