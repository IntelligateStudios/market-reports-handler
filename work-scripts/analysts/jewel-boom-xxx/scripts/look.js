// Opens a local report.html at a width, prints page and scroll widths and missing images, saves screenshots.
// node look.js <report.html> <width> <out prefix>
const { chromium } = require('playwright');
const [file, width, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: Number(width), height: 900 } });
  await p.goto('file://' + file, { waitUntil: 'load' });
  await p.evaluate(async () => { for (const i of document.images) i.loading = 'eager'; window.scrollTo(0, document.body.scrollHeight); });
  await p.waitForTimeout(4000);
  await p.evaluate(() => window.scrollTo(0, 0));
  const info = await p.evaluate(() => ({ inner: innerWidth, scroll: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight, imgs: document.images.length, broken: [...document.images].filter((i) => i.complete && i.naturalWidth === 0).map((i) => i.getAttribute('src')).slice(0, 10) }));
  console.log(JSON.stringify(info));
  await p.screenshot({ path: out + '-top.png' });
  for (const [n, sel] of [['skel', 'img[src^="sheets/reels-gold-pile"]'], ['screens', 'img[src^="game-screens/05"]']]) {
    const el = await p.$(sel);
    if (el) { await el.scrollIntoViewIfNeeded(); await p.waitForTimeout(800); await p.screenshot({ path: `${out}-${n}.png` }); }
  }
  await b.close();
})();
