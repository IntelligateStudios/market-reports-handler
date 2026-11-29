// Plays the public demo: waits for CLICK ANYWHERE TO CONTINUE, presses once, spins, then the pay table.
import { createRequire } from 'node:module';
import fs from 'node:fs';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const [link, out, nSpins = '40'] = process.argv.slice(2);
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';
const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1280, height: 720 }, userAgent: UA });
const page = await context.newPage();
const helper = await context.newPage();
await page.bringToFront();
const log = (...a) => { const s = new Date().toISOString().slice(11, 19) + ' ' + a.join(' '); console.log(s); fs.appendFileSync(out + '/log.txt', s + '\n'); };
const sleep = (s) => new Promise((r) => setTimeout(r, s * 1000));
const shot = async (name) => { try { await page.screenshot({ path: `${out}/${name}.png`, timeout: 90000 }); log('shot', name); } catch (e) { log('shot failed', name, e.message.split('\n')[0]); } };
const pixel = async (x, y) => {
  const buf = await page.screenshot({ clip: { x: x - 2, y: y - 2, width: 4, height: 4 }, timeout: 90000 });
  return helper.evaluate(async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = 4; c.height = 4; const g = c.getContext('2d'); g.drawImage(im, 0, 0); return [...g.getImageData(2, 2, 1, 1).data]; }, buf.toString('base64'));
};
await page.goto(link, { waitUntil: 'domcontentloaded', timeout: 120000 });
log('opened');
let ready = false;
for (let i = 0; i < 90 && !ready; i++) {
  await sleep(8);
  let p; try { p = await pixel(695, 657); } catch (e) { log('pixel failed'); continue; }
  if (i % 5 === 0) { log('pixel', p.join(',')); }
  if (i === 12) await shot('00-loading-a');
  if (i === 25) await shot('00-loading-b');
  if (p[0] > 235 && p[1] > 235 && p[2] > 235) ready = true;
}
log('ready', ready);
await shot('01-loading-end');
if (!ready) { await browser.close(); process.exit(1); }
await page.mouse.click(640, 360);
await sleep(6);
await shot('02-base-at-rest');
const spins = async (from, to) => {
  for (let i = from; i <= to; i++) {
    const n = String(i).padStart(2, '0');
    await page.mouse.click(1123, 375);
    await sleep(1.2);
    await shot(`spin-${n}-a`);
    await sleep(7);
    await shot(`spin-${n}-b`);
    await sleep(3);
    await shot(`spin-${n}-c`);
  }
};
const N = Number(nSpins);
await spins(1, Math.min(14, N));
// menu and pay table
await page.mouse.click(95, 630); await sleep(3); await shot('menu');
await page.mouse.click(660, 378); await sleep(4); await shot('paytable-00');
for (let k = 1; k <= 14; k++) { await page.mouse.move(640, 400); await page.mouse.wheel(0, 520); await sleep(2); await shot(`paytable-${String(k).padStart(2, '0')}`); }
await page.mouse.click(1177, 103); await sleep(3); await shot('after-paytable');
await spins(15, N);
await browser.close();
log('done');
