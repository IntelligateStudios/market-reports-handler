import { createRequire } from 'node:module';
const require = createRequire(process.env.NODE_PATH + '/');
const { chromium } = require('playwright');
const out = process.argv[2];
const browser = await chromium.launch({ args: process.env.GL ? process.env.GL.split(' ') : [] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const short = (u) => u.replace(/[?].*/, '?…').slice(0, 160);
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.log('console', m.type(), m.text().slice(0, 300)); });
page.on('pageerror', (e) => console.log('pageerror', String(e).slice(0, 300)));
page.on('requestfailed', (r) => console.log('failed', short(r.url()), r.failure()?.errorText));
page.on('response', (r) => { if (r.status() >= 400) console.log('status', r.status(), short(r.url())); });
page.on('crash', () => console.log('CRASH'));
page.on('websocket', (w) => console.log('ws', short(w.url())));
await page.goto(process.argv[3], { waitUntil: 'load', timeout: 120000 }).catch((e) => console.log('load', e.message));
for (let i = 1; i <= 6; i++) { await page.waitForTimeout(30000); await page.screenshot({ path: `${out}/d${i}.png` }).catch((e) => console.log('shot', e.message)); console.log('t', i * 30); }
await browser.close();
