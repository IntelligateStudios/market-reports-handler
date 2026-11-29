import { createRequire } from 'node:module';
const require = createRequire(process.env.NODE_PATH + '/');
const { chromium } = require('playwright');
const out = process.argv[3];
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const t0 = Date.now(); const t = () => ((Date.now() - t0) / 1000).toFixed(0).padStart(4);
let n = 0, last = '';
page.on('requestfinished', (r) => { n++; last = r.url().replace(/[?].*/, '').slice(-60); if (!/static-fun|static-common/.test(r.url())) console.log(t(), 'req', r.method(), r.url().replace(/[?].*/, '').slice(0, 110)); });
page.on('requestfailed', (r) => console.log(t(), 'FAIL', r.failure()?.errorText, r.url().replace(/[?].*/, '').slice(-90)));
page.on('console', (m) => { if (m.type() === 'error') console.log(t(), 'console', m.text().slice(0, 200)); });
page.on('pageerror', (e) => console.log(t(), 'pageerror', String(e).slice(0, 200)));
await page.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 }).catch((e) => console.log('load', e.message));
for (let i = 1; i <= 16; i++) { await page.waitForTimeout(30000); await page.screenshot({ path: `${out}/w${String(i).padStart(2, '0')}.png` }); console.log(t(), 'finished', n, last); }
await browser.close();
