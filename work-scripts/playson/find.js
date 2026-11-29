const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
  for (const q of ['king of the sky', 'sugar teddy']) {
    await p.goto('https://slotslaunch.com/?s=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded' }).catch(() => {});
    await p.waitForTimeout(4000);
    const links = await p.evaluate((q) => [...document.querySelectorAll('a[href]')].map((a) => a.href).filter((h) => new RegExp(q.split(' ').filter((w) => w.length > 3).join('|'), 'i').test(h)).slice(0, 8), q);
    console.log(q, JSON.stringify([...new Set(links)]));
  }
  await b.close();
})();
