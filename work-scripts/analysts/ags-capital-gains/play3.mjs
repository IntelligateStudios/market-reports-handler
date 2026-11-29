import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const out = process.argv[2];
const N = Number(process.argv[3] || 30);
const link = 'https://eu-rgs.gameiom.com/games/launch?operatorId=41&gameCode=capital_gains&partnerid=63&moneymode=fun&channel=desktop&language=en_US';
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
await p.goto(link, { waitUntil: 'domcontentloaded' });
await p.waitForTimeout(45000);
await p.screenshot({ path: `${out}/01-main.png` });
await p.mouse.click(135, 670);
await p.waitForTimeout(2000);
await p.mouse.click(267, 320);
await p.waitForTimeout(3000);
await p.screenshot({ path: `${out}/help-0.png` });
for (let i = 1; i <= 9; i++) {
  await p.mouse.click(1121, 568);
  await p.waitForTimeout(1500);
  await p.screenshot({ path: `${out}/help-${i}.png` });
}
await p.mouse.click(637, 571);
await p.waitForTimeout(2500);
await p.screenshot({ path: `${out}/after-help.png` });
for (let i = 1; i <= N; i++) {
  const n = String(i).padStart(2, '0');
  await p.mouse.click(658, 672);
  await p.waitForTimeout(900);
  await p.screenshot({ path: `${out}/s${n}-a.jpg`, quality: 80 });
  await p.waitForTimeout(2600);
  await p.screenshot({ path: `${out}/s${n}-b.png` });
  await p.waitForTimeout(2500);
  await p.screenshot({ path: `${out}/s${n}-c.png` });
}
await b.close();
