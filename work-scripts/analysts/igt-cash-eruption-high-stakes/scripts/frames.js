// Opens a public page, prints its status, iframes (src and data-src), links naming rgsgames, and play buttons. Screenshot to argv[3].
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  const clean = u => (u || '').replace(/IGTGSRID=[^&?#/]+/g, 'IGTGSRID=X').replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1X');
  const seen = new Set();
  p.on('request', r => { const u = r.url(); if (/rgsgames|igt\.com|softwareid/i.test(u) && !seen.has(u.split('?')[0])) { seen.add(u.split('?')[0]); if (seen.size < 8) console.log('req', clean(u).slice(0, 400)); } });
  const r = await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(e => console.log('goto', e.message.slice(0, 150)));
  console.log('status', r && r.status(), await p.title());
  await p.waitForTimeout(6000);
  const info = await p.evaluate(() => ({
    iframes: [...document.querySelectorAll('iframe')].map(f => [f.src, f.getAttribute('data-src')]),
    rgs: [...document.documentElement.outerHTML.matchAll(/https?:[^"'<> ]*(?:rgsgames|softwareid)[^"'<> ]*/gi)].map(m => m[0]).slice(0, 5),
    btn: [...document.querySelectorAll('button,a')].map(e => (e.innerText || '').trim()).filter(t => /^(play|demo|free|try)/i.test(t) && t.length < 40).slice(0, 10),
  }));
  console.log(JSON.stringify(info, null, 1).split('\n').map(clean).join('\n'));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
