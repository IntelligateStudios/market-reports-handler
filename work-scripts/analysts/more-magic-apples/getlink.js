// Prints the provider's demo frame address behind Slotslaunch's Free Play (with its public placeholder) to stdout only.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play');
  for (let i = 0; i < 40; i++) { await p.waitForTimeout(1000); const f = p.frames().find(f => /betman-demo/.test(f.url())); if (f) { console.log(f.url()); break; } }
  await b.close();
})();
