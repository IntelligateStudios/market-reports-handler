// Look at a local report.html at two widths: screenshots and a sideways-scroll check.
import { createRequire } from 'node:module';
const require = createRequire('/opt/node-tools/node_modules/');
const { chromium } = require('playwright');
const [file, out] = process.argv.slice(2);
const browser = await chromium.launch();
try {
  for (const [w, h] of [[1280, 900], [390, 844]]) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    await page.goto('file://' + file, { waitUntil: 'load' });
    await page.waitForTimeout(1500);
    const m = await page.evaluate(() => {
      const imgs = [...document.images];
      return {
        scrollWidth: document.documentElement.scrollWidth,
        clientWidth: document.documentElement.clientWidth,
        height: document.documentElement.scrollHeight,
        images: imgs.length,
        broken: imgs.filter((i) => i.complete && i.naturalWidth === 0).map((i) => i.getAttribute('src')).slice(0, 5),
      };
    });
    console.log(w, JSON.stringify(m));
    await page.screenshot({ path: `${out}/look-${w}-top.png` });
    for (const frac of [0.25, 0.5, 0.75]) {
      await page.evaluate((f) => window.scrollTo(0, document.documentElement.scrollHeight * f), frac);
      await page.waitForTimeout(500);
      await page.screenshot({ path: `${out}/look-${w}-${Math.round(frac * 100)}.png` });
    }
    await page.close();
  }
} finally {
  await browser.close();
}
