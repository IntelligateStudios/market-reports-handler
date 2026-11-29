import { createRequire } from 'node:module';
const require = createRequire(process.env.NODE_PATH + '/');
const { chromium } = require('playwright');
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const t0 = Date.now(); const t = () => ((Date.now() - t0) / 1000).toFixed(0).padStart(4);
const pend = new Map();
page.on('request', (r) => pend.set(r, Date.now()));
const done = (r, s) => { const d = Date.now() - pend.get(r); pend.delete(r); if (d > 4000 || s !== 'ok') console.log(t(), s, (d / 1000).toFixed(1), r.method(), r.url().replace(/[?].*/, '').slice(-90)); };
page.on('requestfinished', (r) => done(r, 'ok'));
page.on('requestfailed', (r) => done(r, 'FAIL ' + r.failure()?.errorText));
await page.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 }).catch((e) => console.log('load', e.message));
for (let i = 0; i < 9; i++) { await page.waitForTimeout(20000); console.log(t(), 'pending', pend.size, [...pend.keys()].slice(0, 4).map((r) => r.url().replace(/[?].*/, '').slice(-70)).join(' | ')); }
await page.screenshot({ path: process.argv[3] });
await browser.close();
