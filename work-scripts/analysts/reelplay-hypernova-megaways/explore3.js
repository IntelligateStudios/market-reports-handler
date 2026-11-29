const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const link = fs.readFileSync(process.argv[2], 'utf8').trim();
  const cl = u => u.replace(/([?&](token|session|sessionid|sid|key|auth|jwt|ticket)=)[^&#]*/gi, '$1…').slice(0, 300);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  p.on('console', m => { if (m.type() === 'error') console.log('console', cl(m.text())); });
  p.on('requestfailed', r => console.log('FAILED', r.method(), cl(r.url()), r.failure()?.errorText));
  p.on('response', r => { if (r.status() >= 400 || r.request().method() !== 'GET') console.log(r.status(), r.request().method(), cl(r.url())); });
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(60000);
  await p.mouse.click(775, 437);
  await p.waitForTimeout(15000);
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
