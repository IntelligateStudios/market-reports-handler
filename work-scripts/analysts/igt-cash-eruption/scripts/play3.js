const { chromium } = require('playwright');
const link = process.argv[2], out = process.argv[3], spins = Number(process.argv[4] || 60);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.jpg`, type: 'jpeg', quality: 92 });
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(45000);
  await p.mouse.click(1120, 210); await p.waitForTimeout(2500);
  for (let i = 1; i <= spins; i++) {
    const n = String(i).padStart(3, '0');
    await p.mouse.click(1115, 370);
    await p.waitForTimeout(2200); await shot(`t${n}-a`);
    await p.waitForTimeout(2200); await shot(`t${n}-b`);
    await p.waitForTimeout(2200); await shot(`t${n}-c`);
  }
  await b.close();
})();
