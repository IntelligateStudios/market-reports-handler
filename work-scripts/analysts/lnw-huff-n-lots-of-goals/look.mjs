import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const [file, out] = process.argv.slice(2);
const b = await chromium.launch();
for (const [w, h] of [[1280, 900], [390, 800]]) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto('file://' + file);
  await p.waitForTimeout(1500);
  const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth, document.images.length, [...document.images].filter((i) => !i.complete || !i.naturalWidth).length]);
  console.log(w, sw);
  await p.screenshot({ path: `${out}/report-${w}.png` });
  await p.close();
}
await b.close();
