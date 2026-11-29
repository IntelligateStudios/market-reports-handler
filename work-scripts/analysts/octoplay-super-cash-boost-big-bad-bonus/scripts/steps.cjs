// Opens the public demo at 1280x720 with the browser's own name, presses START after 55 s, waits 60 s, then runs the steps given:
// "click:x,y" "wait:s" "shot:name" "burst:name,count,ms" (count frames, ms apart) "burstc:name,count,ms,every" (the same, pressing 640,656 every so many frames). Writes PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2]; const steps = process.argv.slice(3);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/super-cash-boost-big-bad-bonus', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(55000); await p.mouse.click(640, 654); await p.waitForTimeout(60000);
  for (const s of steps) {
    const [k, v] = s.split(':');
    if (k === 'click') { const [x, y] = v.split(',').map(Number); await p.mouse.click(x, y); }
    if (k === 'wait') await p.waitForTimeout(Number(v) * 1000);
    if (k === 'shot') await p.screenshot({ path: `${out}/${v}.png` });
    if (k === 'burst') { const [n, c, ms] = v.split(','); for (let i = 0; i < Number(c); i++) { await p.waitForTimeout(Number(ms)); await p.screenshot({ path: `${out}/${n}${String(i).padStart(3, '0')}.png` }); } }
    if (k === 'burstc') { const [n, c, ms, every] = v.split(','); for (let i = 0; i < Number(c); i++) { await p.waitForTimeout(Number(ms)); if (i % Number(every) === Number(every) - 1) await p.mouse.click(640, 656); await p.screenshot({ path: `${out}/${n}${String(i).padStart(3, '0')}.png` }); } }
  }
  await b.close();
})();
