const { chromium } = require('playwright');
const link = process.argv[2], out = process.argv[3];
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(40000);
  await p.mouse.click(1120, 210);
  await p.waitForTimeout(3000);
  await p.screenshot({ path: out + '/b-main.png' });
  await b.close();
})();
