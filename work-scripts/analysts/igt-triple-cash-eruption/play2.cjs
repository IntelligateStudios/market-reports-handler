// Session 2: paytable pages and the bonus buy panel. PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const L = "https://platform.ka.rgsgames.com/skb/gateway?channel=INT&countrycode=AT&currencycode=FPY&language=en&nscode=OLGP&skincode=OLB1&softwareid=200-1700-082&uniqueid=0&locale=en&technology=HTML&presenttype=STD";
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  const w = (s) => p.waitForTimeout(s * 1000);
  await p.goto(L, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await w(55); await p.mouse.click(585, 380); await w(45);
  await p.mouse.click(1170, 375); await w(60); await shot('base');
  await p.mouse.click(1136, 120); await w(5); await shot('b0-buy');
  await p.keyboard.press('Escape'); await w(2); await shot('b1-after-esc');
  await p.mouse.click(1240, 12); await w(3); await shot('p0-console'); await p.mouse.click(640, 94); await w(6); await shot('p1');
  for (let i = 2; i < 12; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 500); await w(1.5); await shot('p' + String(i).padStart(2, '0')); }
  await p.mouse.click(640, 694); await w(3); await shot('p99-closed');
  await b.close();
})();
