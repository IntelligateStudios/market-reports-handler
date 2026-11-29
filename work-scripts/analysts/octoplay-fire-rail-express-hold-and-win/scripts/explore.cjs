// Opens the public demo at 1280x720 and saves screenshots of the steps given as arguments: "click:x,y" "wait:s" "shot:name" "key:K"
const { chromium } = require('playwright');
(async () => {
  const out = process.argv[2]; const steps = process.argv.slice(3);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto('https://lobby-api.octoplay.com/platform/public/launch/fire-rail-express-hold-and-win', { waitUntil: 'domcontentloaded', timeout: 90000 });
  for (let i = 0; i < 50; i++) { await p.waitForTimeout(1000); }
  for (const s of steps) {
    const [k, v] = s.split(':');
    if (k === 'click') { const [x, y] = v.split(',').map(Number); await p.mouse.click(x, y); }
    if (k === 'wait') await p.waitForTimeout(Number(v) * 1000);
    if (k === 'key') await p.keyboard.press(v);
    if (k === 'shot') await p.screenshot({ path: `${out}/${v}.png` });
  }
  await b.close();
})();
