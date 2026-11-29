const { chromium } = require('playwright');
const fs = require('fs');
const link = fs.readFileSync(process.argv[2], 'utf8').trim();
const out = process.argv[3];
const steps = JSON.parse(process.argv[4]); // [[x,y,waitSec,name] | ["key",k,wait,name] | ["wheel",dy,wait,name]]
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(60000);
  await p.screenshot({ path: out + '/00-loaded.png' });
  let i = 1;
  for (const s of steps) {
    if (s[0] === 'key') await p.keyboard.press(s[1]);
    else if (s[0] === 'wheel') { await p.mouse.move(640, 400); await p.mouse.wheel(0, s[1]); }
    else await p.mouse.click(s[0], s[1]);
    await p.waitForTimeout(s[2] * 1000);
    if (s[3]) await p.screenshot({ path: `${out}/${String(i++).padStart(2, '0')}-${s[3]}.png` });
  }
  await b.close();
})();
