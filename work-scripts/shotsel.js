const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, name] of [[1280, 900, 'sel-1280'], [390, 844, 'sel-390']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file:///home/user/market-reports-handler/site/index.html#selected-backgrounds');
    await p.waitForTimeout(800);
    const el = await p.$('section[data-page="selected-backgrounds"] table');
    if (el) await el.scrollIntoViewIfNeeded();
    await p.evaluate(() => {  });
    await p.waitForTimeout(400);
    await p.screenshot({ path: `/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/${name}.png` });
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    const imgs = await p.evaluate(() => [...document.querySelectorAll('section[data-page="selected-backgrounds"] img.thumb')].map(i => i.naturalWidth > 0).filter(Boolean).length);
    console.log(name, 'scrollWidth', sw, 'thumbs loaded', imgs);
  }
  await b.close();
})();
