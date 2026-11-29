// Plays the public demo at 1280x720 with the browser's own name: START, the Extra Chance window (looked at, closed), then N spins with a frame
// every ~1.6 s and a press at 640,656 after each spin (a bonus splash's START). Writes JPEG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2]; const spins = Number(process.argv[3] || 200);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 90 });
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/super-cash-boost-big-bad-bonus', { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(30000); await p.mouse.click(640, 654);
  await p.waitForTimeout(60000); await shot("a0-base");
  await p.mouse.click(1115, 650); await p.waitForTimeout(4000); await shot('a1-extra');
  await p.mouse.click(708, 511); await p.waitForTimeout(3000); await shot('a2-ok'); await p.mouse.click(1115, 650); await p.waitForTimeout(3000); await shot('a3-again'); await p.keyboard.press('Escape'); await p.waitForTimeout(2000); await shot('a4-esc');
  for (let s = 1; s <= spins; s++) {
    const id = String(s).padStart(3, '0');
    await p.mouse.click(1216, 650);
    for (let k = 0; k < 4; k++) { await p.waitForTimeout(k ? 1600 : 700); await shot(`s${id}-${k}`); }
    await p.mouse.click(640, 656);
  }
  await b.close();
})();
