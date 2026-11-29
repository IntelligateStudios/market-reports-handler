// Open each address, print status, title, links that name the game, iframes and visible play/demo buttons.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2];
  const b = await chromium.launch();
  const ctx = await b.newContext({
    viewport: { width: 1280, height: 900 },
    userAgent:
      'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36',
  });
  let n = 0;
  for (const url of process.argv.slice(3)) {
    n++;
    const p = await ctx.newPage();
    try {
      const r = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
      await p.waitForTimeout(6000);
      console.log('==', url, r && r.status(), '|', (await p.title()).slice(0, 100), '|', p.url());
      const links = await p.$$eval('a', (as) =>
        [...new Set(as.map((a) => a.href + ' | ' + (a.innerText || '').trim().slice(0, 50)))].filter((h) =>
          /lightning|high.?stakes/i.test(h),
        ),
      );
      console.log(links.slice(0, 25).join('\n'));
      const btn = await p.$$eval('button, a', (els) =>
        [...new Set(els.map((e) => (e.innerText || '').trim()).filter((t) => /demo|free|play/i.test(t) && t.length < 40))].slice(0, 12),
      );
      console.log('buttons', JSON.stringify(btn));
      console.log('frames', p.frames().map((f) => f.url().slice(0, 150)).join(' ; '));
      await p.screenshot({ path: out + '/probe-' + n + '.png' });
    } catch (e) {
      console.log('==', url, 'ERR', String(e).slice(0, 150));
    }
    await p.close();
  }
  await b.close();
})();
