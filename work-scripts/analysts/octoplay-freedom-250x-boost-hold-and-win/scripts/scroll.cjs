// Scroll Slotslaunch's Octoplay listing to its end and print every game link (reads only).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto('https://slotslaunch.com/octoplay', { waitUntil: 'domcontentloaded', timeout: 60000 });
  let last = 0;
  for (let i = 0; i < 40; i++) {
    await p.mouse.wheel(0, 6000);
    await p.waitForTimeout(1200);
    const more = await p.$('text=/load more|show more/i');
    if (more) await more.click({ timeout: 2000 }).catch(() => {});
    const n = await p.$$eval('a[href*="/octoplay/"]', e => new Set(e.map(a => a.href)).size);
    if (n === last && i > 6) break;
    last = n;
  }
  const links = await p.$$eval('a[href*="/octoplay/"]', e => [...new Set(e.map(a => a.href))]);
  console.log(links.length);
  console.log(links.map(l => l.split('/').pop()).sort().join(' '));
  await b.close();
})();
