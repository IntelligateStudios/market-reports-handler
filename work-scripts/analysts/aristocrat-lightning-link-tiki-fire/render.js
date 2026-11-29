const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  for (const [u, shot] of [['https://slotslaunch.com/aristocrat', 'sl-aristocrat.png'], ['https://slotslaunch.com/search?q=tiki+fire', 'sl-search.png'], ['https://slotslaunch.com/search?q=lightning+link', 'sl-search2.png']]) {
    const p = await ctx.newPage();
    try {
      const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 });
      await p.waitForTimeout(8000);
      const links = await p.$$eval('a', (as) => [...new Set(as.map((a) => a.href))].filter((h) => /aristocrat\/|tiki|lightning/i.test(h)));
      const txt = (await p.innerText('body')).replace(/\s+/g, ' ').slice(0, 700);
      console.log(u, r && r.status(), p.url(), '\n links:', links.slice(0, 40), '\n text:', txt, '\n');
      await p.screenshot({ path: shot });
    } catch (e) { console.log(u, 'ERR', e.message.split('\n')[0]); }
    await p.close();
  }
  await b.close();
})();
