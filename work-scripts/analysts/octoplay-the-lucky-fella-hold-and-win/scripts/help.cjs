// Opens the public demo at 1280x720, starts it, opens HELP in the footer and saves a frame per scroll step. Writes PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/the-lucky-fella-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(55000); await p.mouse.click(640, 654); await p.waitForTimeout(40000); await shot('base');
  await p.mouse.click(241, 711); await p.waitForTimeout(4000); await shot('h00');
  for (let i = 1; i <= 18; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 520); await p.waitForTimeout(900); await shot(`h${String(i).padStart(2, '0')}`); }
  await b.close();
})();
