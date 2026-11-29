// Plays the public demo at 1280x720: intro, transition, N spins with a frame every 2 s, then the help pages. Writes PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2]; const spins = Number(process.argv[3] || 60);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/fire-rail-express-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(8000); await shot('00-loading');
  await p.waitForTimeout(45000); await shot('01-intro');
  await p.mouse.click(640, 654);
  for (let i = 0; i < 15; i++) { await p.waitForTimeout(2000); await shot(`02-transition-${String(i).padStart(2, '0')}`); }
  await shot('03-base');
  let n = 0;
  for (let s = 1; s <= spins; s++) {
    await p.mouse.click(1216, 650);
    await p.waitForTimeout(600); await shot(`s${String(s).padStart(2, '0')}-0`);
    for (let k = 1; k <= 3; k++) { await p.waitForTimeout(1800); await shot(`s${String(s).padStart(2, '0')}-${k}`); }
  }
  await p.waitForTimeout(8000); await shot('90-after');
  await p.mouse.click(229, 711); await p.waitForTimeout(3000); await shot('h00');
  for (let i = 1; i <= 14; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 520); await p.waitForTimeout(900); await shot(`h${String(i).padStart(2, '0')}`); }
  await b.close();
})();
