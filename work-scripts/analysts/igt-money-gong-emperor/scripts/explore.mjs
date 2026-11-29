import { open } from './lib.mjs';
const out = process.argv[2];
const { browser, page } = await open();
const shot = (n) => page.screenshot({ path: `${out}/${n}.png` });
await shot('e0');
await page.mouse.click(1203, 358); await page.waitForTimeout(6000); await shot('e1');
await page.keyboard.press('Space'); await page.waitForTimeout(1200); await shot('e2'); await page.waitForTimeout(6000); await shot('e3');
await browser.close();
