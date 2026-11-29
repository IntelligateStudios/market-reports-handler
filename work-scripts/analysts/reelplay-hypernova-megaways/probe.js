const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  p.on('response', r => { const u = r.url(); if (!/google|analytics/.test(u)) console.log(r.status(), u.replace(/([?&](token|session|key|jwt|ticket)=)[^&]*/gi, '$1…').slice(0, 220)); });
  p.on('console', m => console.log('console', m.type(), m.text().slice(0, 200)));
  p.on('requestfailed', r => console.log('FAILED', r.url().slice(0, 150), r.failure()?.errorText));
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded' }).catch(e => console.log('goto', e.message));
  await p.waitForTimeout(45000);
  console.log('frames', p.frames().map(f => f.url().replace(/([?&](token|session|key|jwt|ticket)=)[^&]*/gi, '$1…')));
  console.log('text', (await p.evaluate(() => document.body.innerText)).slice(0, 500));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
