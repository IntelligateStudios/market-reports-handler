// Opens the public demo at 1280x720, starts it, opens Buy Feature and prints the page's buttons; argument 2 names the option text to buy
// (none: only look). Then saves a frame every ~3 s for the seconds given. Writes PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2]; const pick = process.argv[3] || ''; const secs = Number(process.argv[4] || 0);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/super-cash-boost-big-bad-bonus', { waitUntil: 'domcontentloaded', timeout: 90000 });
  const start = p.getByText('START', { exact: true });
  await start.waitFor({ timeout: 180000 }); await p.waitForTimeout(3000); await start.click();
  const texts = async () => (await p.$$eval('button, [role=button], a', (els) => els.map((e) => { const r = e.getBoundingClientRect(); return (e.innerText || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ') + '@' + Math.round(r.x + r.width / 2) + ',' + Math.round(r.y + r.height / 2); }))).join(' | ');
  await p.waitForTimeout(60000); await shot('b0-base'); console.log('base:', await texts());
  await p.mouse.click(1115, 650); await p.waitForTimeout(5000); await shot('b1-buy'); console.log('buy:', await texts());
  if (pick) {
    const [x, y] = pick.split(',').map(Number); await p.mouse.click(x, y); await p.waitForTimeout(4000); await shot('b2-picked'); console.log('picked:', await texts());
    const more = process.argv.slice(5);
    for (const [i, m] of more.entries()) { const [mx, my] = m.split(',').map(Number); await p.mouse.click(mx, my); await p.waitForTimeout(2500); await shot('b3-step' + i); }
    const t0 = Date.now(); let i = 0;
    while (Date.now() - t0 < secs * 1000) { await p.waitForTimeout(1500); await shot('f' + String(i++).padStart(3, '0')); }
  }
  await b.close();
})();
