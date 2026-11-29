const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({
    viewport: { width: 1280, height: 900 },
    userAgent:
      'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36',
  });
  const p = await ctx.newPage();
  await p.goto('https://slotslaunch.com/aristocrat', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  for (let i = 0; i < 25; i++) {
    await p.mouse.wheel(0, 4000);
    await p.waitForTimeout(700);
    const m = await p.$('text=/load more|show more/i');
    if (m) {
      try {
        await m.click({ timeout: 2000 });
      } catch {}
    }
  }
  const links = await p.$$eval('a', (as) => [...new Set(as.map((a) => a.href))]);
  const games = links.filter((h) => /slotslaunch\.com\/aristocrat\/[a-z0-9-]+$/.test(h));
  console.log('aristocrat listing', games.length);
  console.log(games.join('\n'));
  await p.screenshot({ path: process.argv[2] + '/listing.png' });
  await p.goto('https://slotslaunch.com/games', { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(3000);
  for (const q of ['Lightning Link', 'High Stakes']) {
    const inp = await p.$$('input[placeholder="Search Games"]');
    for (const i of inp) {
      if (await i.isVisible()) {
        await i.fill(q);
        await i.press('Enter').catch(() => {});
        break;
      }
    }
    await p.waitForTimeout(7000);
    const l = await p.$$eval('a', (as) => [...new Set(as.map((a) => a.href))]);
    console.log('search', q, p.url());
    console.log(l.filter((h) => /lightning|stakes/i.test(h)).join('\n'));
    await p.screenshot({ path: process.argv[2] + '/search-' + q.replace(/ /g, '-') + '.png' });
  }
  await b.close();
})();
