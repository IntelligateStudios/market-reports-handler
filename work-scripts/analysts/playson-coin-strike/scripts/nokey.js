const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  p.on('framenavigated', f=>console.log('nav', f.url().replace(/([?&](?:key|token|session|sessionid|sid)=)[^&#]*/gi,'$1…').slice(0,300)));
  const r = await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  console.log('status', r.status());
  await p.waitForTimeout(Number(process.argv[4]||30000));
  console.log((await p.evaluate(()=>document.body.innerText)).slice(0,300));
  await p.screenshot({path: process.argv[3]});
  await b.close();
})();
