const { chromium } = require('playwright');
const link = process.argv[2], out = process.argv[3];
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(45000);
  await p.screenshot({ path: out + '/a-loaded.png' });
  console.log(p.frames().map(f => f.url().slice(0, 120)));
  await b.close();
})();
