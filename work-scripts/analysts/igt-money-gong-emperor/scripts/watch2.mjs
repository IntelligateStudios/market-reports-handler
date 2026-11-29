import { createRequire } from 'node:module';
const require = createRequire(process.env.NODE_PATH + '/');
const { chromium } = require('playwright');
const out = process.argv[3];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const t0 = Date.now(); const t = () => ((Date.now() - t0) / 1000).toFixed(0).padStart(4);
page.on('response', async (r) => { if (/play_isb/.test(r.url())) { const b = await r.text().catch(() => ''); console.log(t(), 'play_isb', r.status(), 'sent:', (r.request().postData() || '').replace(/[0-9a-f]{16,}/gi, '<id>').slice(0, 200), '\n     got:', b.replace(/[0-9a-f]{16,}/gi, '<id>').slice(0, 500)); } });
await page.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 }).catch((e) => console.log('load', e.message));
for (let i = 1; i <= 8; i++) { await page.waitForTimeout(30000); await page.screenshot({ path: `${out}/x${i}.png` }); console.log(t(), 'shot', i); }
await browser.close();
