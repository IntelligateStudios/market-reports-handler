// Scratch: node steps.mjs <out dir> shot:name click:x,y wait:s key:Space ...  (starts on the intro panel)
import { open, press } from './lib.mjs';
const [out, ...steps] = process.argv.slice(2);
const { browser, page, t, isDead } = await open();
for (const s of steps) {
  const [k, v] = s.split(':');
  if (k === 'shot') await page.screenshot({ path: `${out}/${v}.png` });
  else if (k === 'click') { const [x, y] = v.split(',').map(Number); await press(page, x, y); }
  else if (k === 'wait') await page.waitForTimeout(Number(v) * 1000);
  else if (k === 'key') await page.keyboard.press(v);
  if (isDead()) { console.log(t(), 'dead at step', s); break; }
}
console.log(t(), 'end');
await browser.close();
