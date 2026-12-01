// Screenshot of the "Colours three more times" section of the built summary, to check it by eye.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  await p.goto('file:///home/user/market-reports-handler/site/index.html#excel-list-games');
  await p.waitForTimeout(800);
  const h = await p.locator(':is(h1,h2,h3,h4):has-text("Colours three more times"):visible').first();
  await h.scrollIntoViewIfNeeded();
  const box = await h.boundingBox();
  const y = (await p.evaluate(() => window.scrollY)) + box.y;
  await p.evaluate((yy) => window.scrollTo(0, yy - 10), y);
  await p.waitForTimeout(500);
  await p.screenshot({ path: process.argv[2] });
  await p.evaluate(() => window.scrollBy(0, 880));
  await p.waitForTimeout(300);
  await p.screenshot({ path: process.argv[3] });
  const broken = await p.evaluate(() => [...document.images].filter((i) => i.offsetParent && i.complete && !i.naturalWidth).length);
  console.log('broken images', broken, 'scrollWidth', await p.evaluate(() => document.documentElement.scrollWidth));
  await b.close();
})();
