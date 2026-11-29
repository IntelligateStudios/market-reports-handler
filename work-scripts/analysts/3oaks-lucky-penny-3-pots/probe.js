const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  p.on('response', r => { const u=r.url(); if(/betman|api|server/i.test(u) && !/static\./.test(u)) console.log(r.status(), r.request().method(), u.replace(/([?&](?:token|session|sessionid|sid|key)=)[^&#]*/gi,'$1…').slice(0,200)); });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(Number(process.argv[4]||40000));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
