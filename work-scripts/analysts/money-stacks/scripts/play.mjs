// Play the Money Stacks free-play demo by a list of steps and keep frames.
// usage: node play.mjs <out dir> <steps.json>
// steps: ["ready", "shot:<name>", "click:x,y", "key:Space", "wait:<s>", "wheel:x,y,dy",
//         "spins:<n>:x,y:<first s>:<second s>:<prefix>"]  (spins: press, frame after first s and after second s)
// "ready" waits until the reels are drawn (the frame stops being the dark loading screen), at most 180 s.
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('/opt/node-tools/node_modules/');
const { chromium } = require('playwright');
const [out, stepsFile] = process.argv.slice(2);
const steps = JSON.parse(fs.readFileSync(stepsFile, 'utf8'));
fs.mkdirSync(out, { recursive: true });
const LINK =
  'https://eu-rgs.gameiom.com/games/launch?operatorId=41&gameCode=money_stacks&partnerid=63&moneymode=fun&channel=desktop&language=en_US';
const UA =
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';
const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required', '--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] });
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
try {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, userAgent: UA });
  const page = await ctx.newPage();
  page.on('pageerror', (e) => log('pageerror', String(e).slice(0, 160)));
  const popups = [];
  ctx.on('page', (p) => {
    popups.push(p);
    log('popup', p.url().split('?')[0]);
  });
  page.on('framenavigated', (f) => log('frame', f.url().split('?')[0].slice(0, 120)));
  await page.goto(LINK, { waitUntil: 'domcontentloaded', timeout: 60000 });
  const shot = async (name) => {
    await page.screenshot({ path: `${out}/${name}.png` });
    log('shot', name);
  };
  const bright = async () => {
    const buf = await page.screenshot({ clip: { x: 0, y: 150, width: 1280, height: 300 }, type: 'jpeg', quality: 30 });
    return buf.length;
  };
  for (const step of steps) {
    const [kind, ...rest] = step.split(':');
    if (kind === 'ready') {
      const t0 = Date.now();
      while (Date.now() - t0 < 180000) {
        await page.waitForTimeout(5000);
        if ((await bright()) > 40000) break;
      }
      await page.waitForTimeout(6000);
      log('ready after', Math.round((Date.now() - t0) / 1000), 's');
    } else if (kind === 'shot') await shot(rest[0]);
    else if (kind === 'popshot') {
      for (const [i, p] of popups.entries()) {
        await p.setViewportSize({ width: 1280, height: 720 }).catch(() => {});
        await p.waitForTimeout(1500);
        await p.screenshot({ path: `${out}/${rest[0]}-pop${i}.png`, fullPage: true }).catch((e) => log('popshot fail', String(e).slice(0, 100)));
        log('popshot', rest[0], i, p.url().split('?')[0]);
      }
    }
    else if (kind === 'untildark') {
      // wait until the middle of the frame is mostly black (the help overlay), at most N s
      const t0 = Date.now();
      let ok = false;
      const dec = await browser.newPage(); // a blank page of its own decodes the frame (no game CSP there)
      while (Date.now() - t0 < Number(rest[0]) * 1000) {
        await page.waitForTimeout(1500);
        const buf = await page.screenshot({ clip: { x: 880, y: 290, width: 60, height: 40 }, type: 'png' });
        const dark = await dec.evaluate(async (b64) => {
          const img = new Image();
          img.src = 'data:image/png;base64,' + b64;
          await img.decode();
          const c = document.createElement('canvas');
          c.width = img.width;
          c.height = img.height;
          const g = c.getContext('2d');
          g.drawImage(img, 0, 0);
          const d = g.getImageData(0, 0, c.width, c.height).data;
          let s = 0;
          for (let i = 0; i < d.length; i += 4) s += d[i] + d[i + 1] + d[i + 2];
          return s / (d.length / 4) / 3;
        }, buf.toString('base64')).catch(() => 255);
        if (dark < 12) {
          ok = true;
          break;
        }
      }
      await dec.close();
      log('untildark', ok, Math.round((Date.now() - t0) / 1000), 's');
    }
    else if (kind === 'click') {
      const [x, y] = rest[0].split(',').map(Number);
      await page.mouse.click(x, y);
    } else if (kind === 'key') await page.keyboard.press(rest[0]);
    else if (kind === 'wait') await page.waitForTimeout(Number(rest[0]) * 1000);
    else if (kind === 'wheel') {
      const [x, y, dy] = rest[0].split(',').map(Number);
      await page.mouse.move(x, y);
      await page.mouse.wheel(0, dy);
    } else if (kind === 'spins') {
      const [n, at, a, b, prefix] = rest;
      const [x, y] = at.split(',').map(Number);
      for (let i = 1; i <= Number(n); i++) {
        const id = String(i).padStart(3, '0');
        await page.mouse.click(x, y);
        await page.waitForTimeout(Number(a) * 1000);
        await page.screenshot({ path: `${out}/${prefix}${id}-a.png` });
        await page.waitForTimeout((Number(b) - Number(a)) * 1000);
        await page.screenshot({ path: `${out}/${prefix}${id}-b.png` });
      }
      log('spins done', n);
    }
  }
} finally {
  await browser.close();
}
