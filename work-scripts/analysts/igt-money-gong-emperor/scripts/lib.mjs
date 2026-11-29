// Scratch helper: opens the demo, waits for the intro panel, presses its arrow and returns with the base game up.
import { createRequire } from 'node:module';
const require = createRequire(process.env.NODE_PATH + '/');
const { chromium } = require('playwright');
export const LINK = 'https://stage-game-launcher-lux.isoftbet.com/1015/201371?mode=0&cur=USD&lang=en';
export async function open(log = console.log) {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const eye = await browser.newPage();
  const t0 = Date.now();
  const t = () => Math.round((Date.now() - t0) / 1000);
  // mean [r,g,b] of a clip of the game page, decoded in a blank page
  const mean = async (clip) => {
    const b64 = (await page.screenshot({ clip })).toString('base64');
    return eye.evaluate(async (b64) => {
      const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode();
      const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
      const g = c.getContext('2d'); g.drawImage(img, 0, 0);
      const d = g.getImageData(0, 0, c.width, c.height).data; const s = [0, 0, 0];
      for (let i = 0; i < d.length; i += 4) { s[0] += d[i]; s[1] += d[i + 1]; s[2] += d[i + 2]; }
      return s.map((v) => Math.round(v / (d.length / 4)));
    }, b64);
  };
  let dead = false;
  page.on('response', async (r) => { if (/play_isb/.test(r.url())) { const b = await r.text().catch(() => ''); if (process.env.TRACE) log(t(), 'srv', decodeURIComponent(r.request().postData() || '').replace(/[0-9a-f]{8}-[0-9a-f-]{27}/g, '<id>').replace(/\s+/g, ' ').slice(0, 120), '=>', r.status(), b.replace(/[0-9a-f]{8}-[0-9a-f-]{27}/g, '<id>').replace(/\s+/g, ' ').slice(0, 160)); if (/"error"/.test(b)) { dead = true; log(t(), 'SERVER ERROR', b.slice(0, 60)); } } });
  const first = page.waitForResponse((r) => /play_isb/.test(r.url()), { timeout: 420000 });
  await page.goto(LINK, { waitUntil: 'load', timeout: 120000 }).catch((e) => log('load', e.message));
  await first;
  log(t(), 'first server call');
  for (;;) {
    await page.waitForTimeout(2000);
    const [r, g] = await mean({ x: 1198, y: 352, width: 12, height: 12 });
    if (g > 120 && r - g < 40) break; // the intro's grey arrow
    if (dead) throw new Error('session closed by the server before the intro');
    if (t() > 420) throw new Error('no intro in 7 minutes');
  }
  log(t(), 'intro up');
  await page.waitForTimeout(1500);
  return { browser, page, mean, t, isDead: () => dead };
}
export async function press(page, x, y) {
  await page.mouse.move(x, y); await page.waitForTimeout(150);
  await page.mouse.down(); await page.waitForTimeout(120); await page.mouse.up();
}
