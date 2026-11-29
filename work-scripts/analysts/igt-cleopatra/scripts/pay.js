const { chromium } = require('playwright');
const [link, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` }).catch(() => {});
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  for (let i = 0; i < 40; i++) { await p.waitForTimeout(2000); if (p.frames().some(f => /launcher\.html/.test(f.url()))) break; }
  await p.waitForTimeout(25000);
  await p.mouse.click(640, 362); await p.waitForTimeout(6000);
  await p.mouse.click(1034, 16); await p.waitForTimeout(4000);
  await shot('p1');
  console.log(p.frames().map(f => f.url().replace(/;IGTGSRID=[^/?]*/, '').slice(0, 120)).join('\n'));
  for (let i = 2; i <= 8; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 560); await p.waitForTimeout(1200); await shot('p' + i); }
  await b.close();
})();
