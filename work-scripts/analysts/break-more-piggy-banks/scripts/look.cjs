// Opens a local report.html at 1280 and 390 wide, prints page width against viewport, images loaded or broken,
// and saves a full-page screenshot of each width into the folder given.
const { chromium } = require('playwright');
(async () => {
  const [page, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const w of [1280, 390]) {
    const p = await (await b.newContext({ viewport: { width: w, height: 900 } })).newPage();
    await p.goto("file://" + page, { waitUntil: "load" }); await p.evaluate(() => document.querySelectorAll("img").forEach((i) => (i.loading = "eager")));
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } window.scrollTo(0, 0); });
    await p.waitForTimeout(6000);
    const r = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, h: document.body.scrollHeight,
      imgs: document.images.length, broken: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')).slice(0, 10),
      wide: [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > document.documentElement.clientWidth + 1).slice(0, 5).map(e => e.tagName + '.' + e.className) }));
    console.log(w, JSON.stringify(r));
    await p.screenshot({ path: `${out}/report-${w}.png`, fullPage: false });
    await p.screenshot({ path: `${out}/report-${w}-full.png`, fullPage: true });
  }
  await b.close();
})();
