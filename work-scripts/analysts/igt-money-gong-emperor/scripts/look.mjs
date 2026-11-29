import { createRequire } from 'node:module';
const require = createRequire(process.env.NODE_PATH + '/');
const { chromium } = require('playwright');
const [file, out] = process.argv.slice(2);
const b = await chromium.launch();
for (const [n, w, h] of [['desktop', 1280, 900], ['phone', 390, 844]]) {
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto('file://' + file); await p.waitForTimeout(1500);
  const sw = await p.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, [...document.images].filter((i) => !i.complete || !i.naturalWidth).length]);
  console.log(n, 'scroll', sw);
  await p.screenshot({ path: `${out}/report-${n}.png` });
  await p.evaluate(() => { document.querySelectorAll('details').forEach((d) => (d.open = true)); window.scrollTo(0, 2600); }); await p.waitForTimeout(800);
  await p.screenshot({ path: `${out}/report-${n}-2.png` });
}
await b.close();
