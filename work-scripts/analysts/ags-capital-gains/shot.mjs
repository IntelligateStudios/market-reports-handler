import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const [file, out] = process.argv.slice(2);
const b = await chromium.launch();
for (const [w, h, n] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto('file://' + file); await p.waitForTimeout(1500);
  await p.screenshot({ path: `${out}/report-${n}.jpg`, quality: 60, fullPage: true });
  console.log(n, await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, [...document.images].filter(i => !i.complete || !i.naturalWidth).length]));
  await p.close();
}
await b.close();
