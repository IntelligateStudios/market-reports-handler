// open the host page, press its play button, then steps; logs failed requests of the game hosts
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const steps = process.argv.slice(4);
  const cl = u => u.replace(/([?&](token|session|sessionid|sid|key|auth|jwt|ticket)=)[^&#]*/gi, '$1…').slice(0, 260);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  p.on('requestfailed', r => { if (/nyx|sgaws/.test(r.url())) console.log('FAILED', cl(r.url()), r.failure()?.errorText); });
  p.on('response', r => { if (/nyx|sgaws/.test(r.url()) && (r.status() >= 400 || r.request().method() === 'POST')) console.log(r.status(), r.request().method(), cl(r.url())); });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(4000);
  let i = 0;
  for (const s of steps) {
    const [x, y, w] = s.split(',').map(Number);
    await p.mouse.click(x, y);
    await p.waitForTimeout((w || 3) * 1000);
    await p.screenshot({ path: out + '/' + String(i++).padStart(2, '0') + '.png' });
  }
  await b.close();
})();
