const { chromium } = require('playwright');
const link = process.argv[2], out = process.argv[3], spins = Number(process.argv[4] || 60);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(45000);
  await shot('00-intro');
  await p.mouse.click(1120, 210); await p.waitForTimeout(2500);
  await shot('01-base');
  await p.mouse.click(140, 370); await p.waitForTimeout(2000);
  await shot('02-bet');
  await p.mouse.click(613, 510); await p.waitForTimeout(2000);
  await p.mouse.click(1240, 12); await p.waitForTimeout(2000);
  await p.mouse.click(640, 94); await p.waitForTimeout(5000);
  await shot('03-paytable-1');
  console.log(p.frames().map(f => f.url().slice(0, 140)));
  for (let i = 2; i <= 7; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 600); await p.waitForTimeout(1200); await shot('03-paytable-' + i); }
  await p.mouse.click(640, 694); await p.waitForTimeout(2500);
  await shot('04-after-paytable');
  for (let i = 1; i <= spins; i++) {
    const n = String(i).padStart(2, '0');
    await p.mouse.click(1115, 370);
    await p.waitForTimeout(900); await shot(`s${n}-a`);
    await p.waitForTimeout(3600); await shot(`s${n}-b`);
    await p.waitForTimeout(3000); await shot(`s${n}-c`);
  }
  await b.close();
})();
