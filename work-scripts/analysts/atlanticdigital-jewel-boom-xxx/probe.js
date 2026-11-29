// Opens an address and reports status, frames (session values hidden), console errors; takes a screenshot.
const { chromium } = require('playwright');
const hide = (u) => u.replace(/([?&;](?:mgckey|token|session|sessionid|sid|key|auth|jwt|bp_guid)=)[^&#]*/gi, (m, a) => a + '<' + (m.length - a.length) + ' chars>');
(async () => {
  const [url, wait, shot] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const seen = [];
  p.on('response', (r) => { const u = r.url(); if (!/\.(png|jpg|webp|mp3|ogg|m4a|woff2?|css)(\?|$)/.test(u)) seen.push(r.status() + ' ' + r.request().method() + ' ' + hide(u).slice(0, 220)); });
  p.on('console', (m) => { if (m.type() === 'error') console.log('console', hide(m.text()).slice(0, 200)); });
  const resp = await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch((e) => console.log('goto', e.message));
  console.log('status', resp && resp.status());
  await p.waitForTimeout(Number(wait || 30000));
  for (const f of p.frames()) console.log('frame', hide(f.url()).slice(0, 300));
  console.log(seen.slice(0, 60).join('\n'));
  console.log('body', (await p.evaluate(() => document.body.innerText).catch(() => '')).slice(0, 400));
  await p.screenshot({ path: shot });
  await b.close();
})();
