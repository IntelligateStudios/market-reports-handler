// Opens the public demo at 1280x720 and saves a screenshot every 10 s for a minute, printing failed requests. Writes to the folder given.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  p.on('requestfailed', (r) => console.log('FAILED', r.url().slice(0, 90), r.failure()?.errorText));
  p.on('response', (r) => { if (r.status() >= 400) console.log(r.status(), r.url().slice(0, 90)); });
  try { await p.goto('https://lobby-api.octoplay.com/platform/public/launch/super-cash-boost-big-bad-bonus', { waitUntil: 'domcontentloaded', timeout: 60000 }); } catch (e) { console.log('goto', e.message.slice(0, 200)); }
  for (let i = 0; i < 6; i++) { await p.waitForTimeout(10000); await p.screenshot({ path: `${process.argv[2]}/d${i}.png` }); console.log(i, p.url().slice(0, 80)); }
  await b.close();
})();
