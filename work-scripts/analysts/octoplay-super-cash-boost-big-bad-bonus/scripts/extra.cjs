// Opens the public demo at 1280x720, presses START, waits for the opening sequence, lists the page's buttons and presses the one that reads EXTRA CHANCE
// through the DOM, saving a frame after each step. Writes PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/super-cash-boost-big-bad-bonus', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(40000); await p.mouse.click(640, 654); await p.waitForTimeout(75000);
  for (const f of p.frames()) {
    const t = await f.$$eval('button, [role=button], a', (els) => els.map((e) => { const r = e.getBoundingClientRect(); return (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ') + '@' + Math.round(r.x + r.width / 2) + ',' + Math.round(r.y + r.height / 2); })).catch(() => []);
    console.log(f.url().slice(0, 60), t.join(' | '));
    const btn = f.getByText('EXTRA', { exact: false }).first();
    if (await btn.count()) { await btn.click({ timeout: 5000 }).catch((e) => console.log('click', e.message.slice(0, 100))); await p.waitForTimeout(5000); await shot('x1-window'); 
      const t2 = await f.$$eval('button, [role=button]', (els) => els.map((e) => { const r = e.getBoundingClientRect(); return (e.innerText || '').trim().replace(/\s+/g, ' ') + '@' + Math.round(r.x + r.width / 2) + ',' + Math.round(r.y + r.height / 2); })).catch(() => []); console.log('after:', t2.join(' | ')); }
  }
  await shot('x2-end');
  await b.close();
})();
