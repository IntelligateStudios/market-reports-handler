const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto(process.argv[2], { waitUntil: 'networkidle', timeout: 90000 }).catch(e=>console.log('goto', e.message));
  await p.waitForTimeout(4000);
  console.log('url', p.url());
  console.log((await p.evaluate(() => document.body.innerText)).slice(0, 2500));
  console.log(JSON.stringify(await p.$$eval('a,button', els => els.map(e => [(e.innerText||'').trim().slice(0,40), e.getAttribute('href')]).filter(x => x[0]))));
  await p.screenshot({ path: process.argv[3], fullPage: true });
  await b.close();
})();
