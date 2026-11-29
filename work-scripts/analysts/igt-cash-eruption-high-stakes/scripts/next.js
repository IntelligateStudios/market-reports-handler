// Opens the next.io demo page, prints the markup of the demo block, presses its play control and prints frames and game requests.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  const clean = u => (u || '').replace(/IGTGSRID=[^&?#/]+/g, 'IGTGSRID=X').replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1X');
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  const html = await p.evaluate(() => { const f = [...document.querySelectorAll('[class*=demo],[class*=Demo],[data-demo],[class*=game-frame],[class*=iframe]')].map(e => e.outerHTML.replace(/\s+/g, ' ').slice(0, 1200)); return f.slice(0, 6); });
  console.log(html.map(clean).join('\n---\n'));
  await p.mouse.click(440, 720);
  await p.waitForTimeout(25000);
  for (const f of p.frames()) console.log('frame', clean(f.url()).slice(0, 600));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
