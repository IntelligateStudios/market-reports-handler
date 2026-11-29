const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  for (const u of process.argv.slice(2)) {
    const p = await ctx.newPage();
    try {
      const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await p.waitForTimeout(6000);
      const t = await p.evaluate(() => document.body.innerText);
      console.log('\n==', u, r.status(), await p.title());
      console.log((t.match(/[^\n]*(demo|free play|play for free|not available)[^\n]*/gi) || []).slice(0, 8).map(s => s.slice(0, 200)).join('\n'));
      console.log('iframes', JSON.stringify(await p.$$eval('iframe', e => e.map(i => (i.src || i.dataset.src || '').slice(0, 150)))));
    } catch (e) { console.log('ERR', u, e.message.slice(0, 150)); }
    await p.close();
  }
  await b.close();
})();
