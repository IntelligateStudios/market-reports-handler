// Screenshots a local report.html at 1280 and 390 wide and reports page width against the viewport and missing images.
//   node shot_report.mjs <report.html> <out prefix>
import { createRequire } from 'node:module';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const [file, out] = process.argv.slice(2);
const browser = await chromium.launch();
for (const w of [1280, 390]) {
  const page = await browser.newPage({ viewport: { width: w, height: 900 } });
  await page.goto('file://' + file, { waitUntil: 'load' });
  await page.evaluate(async () => {
    for (const img of document.images) img.loading = 'eager';
    await Promise.all([...document.images].map((i) => (i.complete ? 0 : new Promise((r) => { i.onload = i.onerror = r; }))));
  });
  const info = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    images: document.images.length,
    broken: [...document.images].filter((i) => !i.naturalWidth).map((i) => i.getAttribute('src')).slice(0, 10),
    height: document.documentElement.scrollHeight,
  }));
  console.log(w, JSON.stringify(info));
  await page.screenshot({ path: `${out}-${w}-top.png` });
  await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight * 0.45));
  await page.screenshot({ path: `${out}-${w}-mid.png` });
  await page.close();
}
await browser.close();
