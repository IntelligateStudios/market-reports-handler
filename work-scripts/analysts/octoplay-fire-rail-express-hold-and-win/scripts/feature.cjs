// Opens the public demo at 1280x720, starts it, opens Buy Feature, clicks the points given (free-play money), then saves a frame every ~2 s. Writes PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2]; const secs = Number(process.argv[3]); const pts = process.argv.slice(4);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/fire-rail-express-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(50000); await p.mouse.click(640, 654); await p.waitForTimeout(35000);
  await p.mouse.click(1115, 650); await p.waitForTimeout(4000); await shot('a0-panel');
  for (const [i, m] of pts.entries()) { const [x, y] = m.split(',').map(Number); await p.mouse.click(x, y); await p.waitForTimeout(2500); await shot('a' + (i + 1) + '-click'); }
  const t0 = Date.now(); let i = 0;
  while (Date.now() - t0 < secs * 1000) { await p.waitForTimeout(1200); if (i % 8 === 7) await p.mouse.click(640, 656); await shot('f' + String(i++).padStart(3, '0')); }
  await b.close();
})();
