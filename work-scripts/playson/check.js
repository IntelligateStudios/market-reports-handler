// Opens a Slotslaunch page, presses Free Play, and reports whether Playson's server refuses the location.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const page of process.argv.slice(2)) {
    const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36' });
    const seen = []; let status = null;
    p.on('response', async (r) => { const u = r.url(); if (/\/connect\?/.test(u)) seen.push(r.status()); if (/\/launch\?/.test(u) && r.request().isNavigationRequest()) seen.push('launch ' + (u.match(/gameName=([^&]+)/) || [])[1]); });
    const res = await p.goto(page, { waitUntil: 'domcontentloaded' }).catch((e) => null);
    status = res ? res.status() : 'no answer';
    const title = await p.title().catch(() => '');
    await p.click('button.js-free-play').catch(() => {});
    await p.waitForTimeout(40000);
    const text = (await Promise.all(p.frames().map((f) => f.evaluate(() => document.body ? document.body.innerText.slice(0, 300) : '').catch(() => '')))).join(' | ').replace(/\s+/g, ' ');
    console.log(JSON.stringify({ page, status, title: title.slice(0, 70), seen, refused: /not available in your country/i.test(text) }));
    await p.close();
  }
  await b.close();
})();
