// Print the 3 Oaks demo frame address from the Slotslaunch page (stdout only; nothing written).
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  let link = null;
  p.on('request', (r) => { if (/betman-demo\.head\.3oaks\.com\/betman-demo\/game\//.test(r.url()) && r.resourceType() === 'document') link = r.url(); });
  await p.goto('https://slotslaunch.com/3-oaks-gaming/lucky-penny-3-pots-super-wheel', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play', { timeout: 10000 });
  for (let i = 0; i < 40 && !link; i++) await p.waitForTimeout(1000);
  await b.close();
  if (!link) { console.error('no link'); process.exit(1); }
  process.stdout.write(link);
})();
