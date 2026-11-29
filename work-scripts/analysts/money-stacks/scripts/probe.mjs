// Probe the Money Stacks free-play demo: open it, take a frame every few seconds, report console errors.
// usage: node probe.mjs <out dir> [seconds]
import { createRequire } from 'node:module';
const require = createRequire('/opt/node-tools/node_modules/');
const { chromium } = require('playwright');
const out = process.argv[2];
const secs = Number(process.argv[3] || 90);
const LINK =
  'https://eu-rgs.gameiom.com/games/launch?operatorId=41&gameCode=money_stacks&partnerid=63&moneymode=fun&channel=desktop&language=en_US';
const UA =
  'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';
const browser = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required', '--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] });
try {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, userAgent: UA });
  const page = await ctx.newPage();
  page.on('console', (m) => {
    if (['error', 'warning'].includes(m.type())) console.log('console', m.type(), m.text().slice(0, 200));
  });
  page.on('pageerror', (e) => console.log('pageerror', String(e).slice(0, 200)));
  page.on('requestfailed', (r) => console.log('failed', r.url().split('?')[0].slice(0, 150), r.failure()?.errorText));
  await page.goto(LINK, { waitUntil: 'domcontentloaded', timeout: 60000 });
  for (let t = 5; t <= secs; t += 5) {
    await page.waitForTimeout(5000);
    await page.screenshot({ path: `${out}/t${String(t).padStart(3, '0')}.png` });
  }
  const frames = page.frames().map((f) => f.url().split('?')[0]);
  console.log('frames', frames);
} finally {
  await browser.close();
}
