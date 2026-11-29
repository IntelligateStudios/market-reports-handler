import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const out = process.argv[2];
const N = Number(process.argv[3] || 30);
const link = 'https://eu-rgs.gameiom.com/games/launch?operatorId=41&gameCode=capital_gains&partnerid=63&moneymode=fun&channel=desktop&language=en_US';
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
const t0 = Date.now();
const T = () => ((Date.now() - t0) / 1000).toFixed(0);
p.on('websocket', (ws) => { console.log(T(), 'ws open', ws.url().split('?')[0]); ws.on('close', () => console.log(T(), 'ws close')); });
await p.goto(link, { waitUntil: 'domcontentloaded' });
await p.waitForTimeout(25000);
await p.screenshot({ path: `${out}/01-main.png` });
for (let i = 1; i <= N; i++) {
  const n = String(i).padStart(2, '0');
  await p.mouse.click(658, 672);
  await p.waitForTimeout(900);
  await p.screenshot({ path: `${out}/s${n}-a.jpg`, quality: 80 });
  await p.waitForTimeout(2800);
  await p.screenshot({ path: `${out}/s${n}-c.png` });
  console.log(T(), 'spin', i);
}
await b.close();
