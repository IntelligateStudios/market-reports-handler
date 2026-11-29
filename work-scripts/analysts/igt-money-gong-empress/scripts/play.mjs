// Scratch: plays the free-play demo as a player would and keeps frames. node play.mjs <out dir> <spins> [pay]
import { open, press } from './lib.mjs';
const [out, spinsArg, pay] = process.argv.slice(2);
const { browser, page, t, isDead } = await open();
const shot = (n) => page.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 92 }).then(() => console.log(t(), n));
await shot('00-intro');
await press(page, 1203, 358);
await page.waitForTimeout(5000);
await shot('01-base');
const N = Number(spinsArg);
for (let i = 1; i <= N && !isDead(); i++) {
  const id = String(i).padStart(2, '0');
  await press(page, 1203, 358);
  await page.waitForTimeout(900);
  if (i <= 3) await shot(`s${id}-a`);
  await page.waitForTimeout(2600);
  await shot(`s${id}-b`);
  await page.waitForTimeout(2500);
  await shot(`s${id}-c`);
  await page.waitForTimeout(1500);
}
if (pay && !isDead()) {
  await page.waitForTimeout(3000);
  await press(page, 1205, 455); await page.waitForTimeout(2500); await shot('p0-bet');
  await press(page, 414, 20); await page.waitForTimeout(2500); await shot('p1-pay');
  for (let k = 2; k <= 9 && !isDead(); k++) { await page.mouse.move(640, 400); await page.mouse.wheel(0, 600); await page.waitForTimeout(1500); await shot(`p${k}-pay`); }
  await press(page, 864, 20); await page.waitForTimeout(2500); await shot('q-auto');
}
console.log(t(), isDead() ? 'DEAD' : 'end');
await browser.close();
