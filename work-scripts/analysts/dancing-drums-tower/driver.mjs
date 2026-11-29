// Plays the public free-play demo of Dancing Drums Tower (play money) at 1280x720 with the desktop Chrome name,
// as tools/capture.mjs does, driven by commands appended to <out>/cmd.txt, one per line:
//   shot <name> | click <x> <y> | move <x> <y> | wheel <x> <y> <dy> | wait <s> | spin <n> <first index> | quit
//   spin: press the spin button (1123,375), move the mouse off, wait 9 s, shot spin-<k>; while the spin button's
//   centre is white (a win or a feature still showing) take up to 3 more frames 5 s apart, then press it to go on.
// Writes screenshots and log.txt only, never an address. Saves the bodies of the drums' .gltf files the client
// loads into <out>/gltf/ (file name only, no query), for reading the 3D drums' structure.
//   node driver.mjs "<demo link>" <out dir>
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const [link, out] = process.argv.slice(2);
fs.mkdirSync(out + '/gltf', { recursive: true });
const cmdFile = out + '/cmd.txt';
if (!fs.existsSync(cmdFile)) fs.writeFileSync(cmdFile, '');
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
page.on('response', async (r) => {
  try {
    const u = new URL(r.url());
    const name = path.basename(u.pathname);
    if (/\.gltf$/i.test(name)) {
      fs.writeFileSync(path.join(out, 'gltf', name), await r.body());
      log('kept', name);
    }
  } catch (e) {}
});
const sleep = (s) => new Promise((r) => setTimeout(r, s * 1000));
const shot = async (name) => {
  try {
    await page.screenshot({ path: `${out}/${name}.png`, timeout: 120000 });
    log('shot', name);
  } catch (e) {
    log('shot failed', name, e.message.split('\n')[0]);
  }
};
const pixel = async (x, y) => {
  const buf = await page.screenshot({ clip: { x: x - 2, y: y - 2, width: 4, height: 4 }, timeout: 120000 });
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
await page.goto(link, { waitUntil: 'domcontentloaded', timeout: 180000 });
log('opened');
let done = 0;
let quit = false;
while (!quit) {
  const lines = fs.readFileSync(cmdFile, 'utf8').split('\n').filter((l) => l.trim());
  if (done >= lines.length) {
    await sleep(2);
    continue;
  }
  const [cmd, ...a] = lines[done++].trim().split(/\s+/);
  log('cmd', cmd, a.join(' '));
  try {
    if (cmd === 'shot') await shot(a[0]);
    else if (cmd === 'click') await page.mouse.click(+a[0], +a[1]);
    else if (cmd === 'move') await page.mouse.move(+a[0], +a[1]);
    else if (cmd === 'wheel') {
      await page.mouse.move(+a[0], +a[1]);
      await page.mouse.wheel(0, +a[2]);
    } else if (cmd === 'wait') await sleep(+a[0]);
    else if (cmd === 'pixel') log('pixel', a[0], a[1], (await pixel(+a[0], +a[1])).join(','));
    else if (cmd === 'spin') {
      const n = +a[0];
      const first = +(a[1] || 1);
      for (let i = first; i < first + n; i++) {
        const k = String(i).padStart(3, '0');
        await page.mouse.click(1123, 375);
        await page.mouse.move(640, 705);
        await sleep(9);
        await shot(`spin-${k}`);
        for (let m = 1; m <= 3; m++) {
          let p;
          try {
            p = await pixel(1147, 360);
          } catch (e) {
            break;
          }
          if (!white(p)) break;
          await sleep(5);
          await shot(`spin-${k}-busy-${m}`);
          if (m === 3) {
            await page.mouse.click(1123, 375);
            await page.mouse.move(640, 705);
            await sleep(3);
          }
        }
        if (fs.readFileSync(cmdFile, 'utf8').includes('\nstop')) {
          log('stopped by cmd');
          break;
        }
      }
      log('spins done');
    } else if (cmd === 'quit') quit = true;
  } catch (e) {
    log('error', cmd, e.message.split('\n')[0]);
  }
}
await browser.close();
log('closed');
