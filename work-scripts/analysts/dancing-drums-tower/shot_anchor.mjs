// Screenshots a local report.html at given anchors, 1280 wide.  node shot_anchor.mjs <report.html> <out prefix> <id> ...
import { createRequire } from 'node:module';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const [file, out, ...ids] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
await page.goto('file://' + file, { waitUntil: 'load' });
for (const id of ids) {
  await page.evaluate((id) => document.getElementById(id).scrollIntoView(), id);
  await page.waitForTimeout(800);
  await page.screenshot({ path: `${out}-${id}.png` });
}
await browser.close();
