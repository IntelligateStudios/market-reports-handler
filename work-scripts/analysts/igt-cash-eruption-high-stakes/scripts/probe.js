// Opens the Slotslaunch page, lists play controls and iframes, presses the free-play control, prints frames.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  const info = await p.evaluate(() => ({
    iframes: [...document.querySelectorAll('iframe')].map(f => [f.id, f.className, f.src, f.getAttribute('data-src')]),
    ctl: [...document.querySelectorAll('[class*=play],[class*=Play],[id*=play]')].slice(0, 30).map(e => [e.tagName, e.id, e.className.toString().slice(0, 80), (e.innerText || '').trim().slice(0, 40)]),
  }));
  console.log(JSON.stringify(info, null, 1));
  for (const sel of ['button.js-free-play', '.js-free-play', '[class*=free-play]']) {
    const el = await p.$(sel);
    if (el) { await el.scrollIntoViewIfNeeded(); await el.click({ timeout: 5000 }).then(() => console.log('clicked', sel)).catch(e => console.log('fail', sel, e.message.slice(0, 100))); break; }
  }
  await p.waitForTimeout(30000);
  const clean = u => u.replace(/IGTGSRID=[^&?#/]+/g, 'IGTGSRID=X').replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1X');
  for (const f of p.frames()) console.log('frame', clean(f.url()).slice(0, 500));
  await p.screenshot({ path: process.argv[3], fullPage: false });
  await b.close();
})();
