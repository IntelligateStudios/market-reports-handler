// VegasSlotsOnline page: press Play for Free, wait, screenshot the game frame element, print failed requests and the frame's visible text.
const { chromium } = require('playwright');
(async () => {
  const [url, waitMs, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const bad = [], hosts = {};
  p.on('response', r => { try { const h = new URL(r.url()).host; hosts[h] = (hosts[h] || 0) + 1; } catch {} if (r.status() >= 400) bad.push(r.status() + ' ' + r.url().split('?')[0].slice(0, 120)); });
  p.on('requestfailed', r => bad.push('FAILED ' + (r.failure() || {}).errorText + ' ' + r.url().split('?')[0].slice(0, 120)));
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(4000);
  await p.click('text=/^play for free$/i', { timeout: 5000 });
  await p.waitForTimeout(Number(waitMs));
  const fr = p.frames().find(f => /gameassists/.test(f.url()) && /htmlgames/.test(f.url()));
  console.log('frame', fr ? fr.url().split('?')[0] : 'none');
  if (fr) { const el = await fr.frameElement(); await el.scrollIntoViewIfNeeded(); await el.screenshot({ path: out }); console.log('text', (await fr.evaluate(() => document.body.innerText).catch(() => '')).replace(/\s+/g, ' ').slice(0, 300)); }
  console.log('bad', JSON.stringify(bad.filter(x => !/clicky|google|doubleclick/.test(x)).slice(0, 10)));
  console.log('hosts', JSON.stringify(Object.entries(hosts).sort((a, b) => b[1] - a[1]).slice(0, 10)));
  await b.close();
})();
