const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  await p.goto('https://slotslaunch.com/playson', { waitUntil: 'domcontentloaded' });
  for (let i = 0; i < 40; i++) { await p.mouse.wheel(0, 6000); await p.waitForTimeout(500); const more = await p.$('text=/load more/i'); if (more) await more.click().catch(() => {}); }
  const links = await p.evaluate(() => [...new Set([...document.querySelectorAll('a[href*="/playson/"]')].map((a) => a.href))]);
  console.log(links.length, JSON.stringify(links.filter((h) => /king|sky|sugar/i.test(h))));
  await b.close();
})();
