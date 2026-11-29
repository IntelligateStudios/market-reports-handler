// pay.js <link> <outdir>: opens the paytable from the console menu and saves its pages.
const { chromium } = require('playwright');
const [link, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(30000);
  await p.mouse.click(586, 380);
  await p.waitForTimeout(22000);
  await p.mouse.click(1178, 356);
  await p.waitForTimeout(5000);
  await p.mouse.click(1240, 12); await p.waitForTimeout(3000);
  await p.screenshot({ path: `${out}/menu.png` });
  await p.mouse.click(640, 159); await p.waitForTimeout(7000);
  for (let i = 0; i < 12; i++) { await p.screenshot({ path: `${out}/pay${String(i).padStart(2, '0')}.png` }); await p.mouse.move(640, 400); await p.mouse.wheel(0, 600); await p.waitForTimeout(1000); }
  await b.close();
})();
