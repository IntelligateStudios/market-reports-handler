const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto('https://slotslaunch.com/blueprint-gaming/frankensteins-fortune', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play');
  await p.waitForTimeout(20000);
  for (const f of p.frames()) if (/blueprintgaming/.test(f.url())) console.log(f.url().replace(/bp_guid=[^&#]*/g, 'bp_guid=GUIDHERE'));
  await b.close();
})();
