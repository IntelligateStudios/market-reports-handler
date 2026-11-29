// Scratch: opens the demo, enters the base game, opens the game's own Bonus Buy panel and keeps frames. node play2.mjs <out dir> ["x,y x,y" presses after the panel]
import { open, press } from './lib.mjs';
const [out, pts] = process.argv.slice(2);
const { browser, page, t, isDead } = await open();
const shot = (n) => page.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 92 }).then(() => console.log(t(), n));
await press(page, 1203, 358);
await page.waitForTimeout(4000);
await press(page, 138, 490);
await page.waitForTimeout(2500);
await shot('b0-panel');
let k = 1;
for (const p of (pts || '').split(' ').filter(Boolean)) {
  const [x, y] = p.split(',').map(Number);
  await press(page, x, y);
  await page.waitForTimeout(2500);
  await shot(`b${k++}-after-${x}-${y}`);
}
for (let i = 0; i < 14 && !isDead(); i++) { await page.waitForTimeout(3500); await shot(`c${String(i).padStart(2, '0')}`); }
console.log(t(), isDead() ? 'DEAD' : 'end');
await browser.close();
