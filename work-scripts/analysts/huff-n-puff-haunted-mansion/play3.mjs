// Plays the public free-play demo of Huff N Puff Haunted Mansion (play money) at 1280x720 with the desktop Chrome
// name, as tools/capture.mjs does. Writes screenshots and log.txt only, never an address.
//   node play3.mjs "<demo link>" <out dir> [spins]
// Waits for CLICK ANYWHERE TO CONTINUE (white at 695,657), presses once, opens Information (menu 95,630, then
// 660,505) and scrolls it, closes it, then spins. After each landed frame it reads the spin button's centre:
// white there means the reels or a presentation are still running (a feature, a big win), and frames are taken
// until the button is back, pressing the middle of the screen when a card waits for a click.
import { createRequire } from 'node:module';
import fs from 'node:fs';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const [link, out, nSpins = '45'] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';
const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1280, height: 720 }, userAgent: UA });
const page = await context.newPage();
const helper = await context.newPage();
await page.bringToFront();
const log = (...a) => {
  const s = new Date().toISOString().slice(11, 19) + ' ' + a.join(' ');
  console.log(s);
  fs.appendFileSync(out + '/log.txt', s + '\n');
};
const sleep = (s) => new Promise((r) => setTimeout(r, s * 1000));
const shot = async (name) => {
  try {
    await page.screenshot({ path: `${out}/${name}.png`, timeout: 90000 });
    log('shot', name);
  } catch (e) {
    log('shot failed', name, e.message.split('\n')[0]);
  }
};
const pixel = async (x, y) => {
  const buf = await page.screenshot({ clip: { x: x - 2, y: y - 2, width: 4, height: 4 }, timeout: 90000 });
  return helper.evaluate(
    async (b64) => {
      const im = new Image();
      im.src = 'data:image/png;base64,' + b64;
      await im.decode();
      const c = document.createElement('canvas');
      c.width = 4;
      c.height = 4;
      const g = c.getContext('2d');
      g.drawImage(im, 0, 0);
      return [...g.getImageData(2, 2, 1, 1).data];
    },
    buf.toString('base64'),
  );
};
const white = (p) => p[0] > 225 && p[1] > 225 && p[2] > 225;
await page.goto(link, { waitUntil: 'domcontentloaded', timeout: 120000 });
log('opened');
let ready = false;
for (let i = 0; i < 100 && !ready; i++) {
  await sleep(8);
  let p;
  try {
    p = await pixel(695, 657);
  } catch (e) {
    log('pixel failed');
    continue;
  }
  if (i % 5 === 0) log('pixel', p.join(','));
  if (white(p)) ready = true;
}
log('ready', ready);
await shot('01-loading-end');
if (!ready) {
  await browser.close();
  process.exit(1);
}
await page.mouse.click(640, 360);
await sleep(6);
await shot('02-base-at-rest');
// Information page, kept short so the demo session does not lapse while no spin is sent
await page.mouse.click(95, 630);
await sleep(3);
await page.mouse.click(660, 505);
await sleep(5);
await shot('info-00');
for (let k = 1; k <= 5; k++) {
  await page.mouse.move(640, 400);
  await page.mouse.wheel(0, 450);
  await sleep(2);
  await shot(`info-${String(k).padStart(2, '0')}`);
}
await page.mouse.click(1177, 103);
await sleep(3);
await shot('after-info');
// the demo's "You are not currently logged in" box: flat grey-black at both upper corners and its middle
const grey = (p, max) => p[0] < max && p[1] < max && p[2] < max && Math.abs(p[0] - p[2]) < 6;
const expired = async () => {
  try {
    const a = await pixel(515, 300);
    const b = await pixel(765, 300);
    const c = await pixel(640, 432);
    return grey(a, 30) && grey(b, 30) && grey(c, 12);
  } catch (e) {
    return false;
  }
};
const N = Number(nSpins);
let extra = 0;
for (let i = 1; i <= N; i++) {
  const n = String(i).padStart(2, '0');
  await page.mouse.click(1123, 375);
  await sleep(9);
  await shot(`spin-${n}`);
  if (await expired()) {
    log('session expired at spin', n);
    break;
  }
  // still busy? take frames until the spin button is back
  let busy = 0;
  for (let k = 0; k < 30; k++) {
    let p;
    try {
      p = await pixel(1123, 375);
    } catch (e) {
      break;
    }
    if (!white(p)) break;
    busy++;
    if (busy === 1) log('busy after spin', n);
    await sleep(6);
    await shot(`spin-${n}-busy-${String(busy).padStart(2, '0')}`);
    extra++;
    if (busy % 5 === 0) {
      await page.mouse.click(640, 360);
      log('pressed centre');
    }
  }
}
log('extra frames', extra);
await browser.close();
log('done');
