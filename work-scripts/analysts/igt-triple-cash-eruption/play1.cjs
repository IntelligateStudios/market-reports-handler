// Session 1: intro, base game, 30 spins, paytable, the bonus buy panel. Writes PNG frames to the folder given.
const { chromium } = require('playwright');
(async () => {
  const L = "https://platform.ka.rgsgames.com/skb/gateway?channel=INT&countrycode=AT&currencycode=FPY&language=en&nscode=OLGP&skincode=OLB1&softwareid=200-1700-082&uniqueid=0&locale=en&technology=HTML&presenttype=STD";
  const out = process.argv[2];
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` });
  const w = (s) => p.waitForTimeout(s * 1000);
  await p.goto(L, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await w(50); await shot('00-loading'); await p.mouse.click(585, 380); await w(40); await shot('01-intro-panel');
  await p.mouse.click(1170, 375);
  for (let i = 0; i < 20; i++) { await w(3); await shot(`02-intro-${String(i).padStart(2, '0')}`); }
  await shot('03-base');
  for (let n = 1; n <= 30; n++) {
    const k = String(n).padStart(2, '0');
    await p.mouse.click(1170, 375); await w(0.9); await shot(`s${k}-a`); await w(2.6); await shot(`s${k}-b`); await w(2.5); await shot(`s${k}-c`); await w(3); await shot(`s${k}-d`);
  }
  await w(6);
  await p.mouse.click(1240, 12); await w(2); await shot('p0-console'); await p.mouse.click(640, 94); await w(4); await shot('p1');
  for (let i = 2; i < 9; i++) { await p.mouse.move(640, 400); await p.mouse.wheel(0, 600); await w(1.5); await shot('p' + i); }
  await p.mouse.click(640, 694); await w(3); await shot('p9-closed');
  await p.mouse.click(1136, 120); await w(4); await shot('b0-buy');
  await b.close();
})();
