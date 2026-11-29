// Prints the markup around the game iframe on the Slotslaunch page.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  const html = await p.evaluate(() => { const f = document.querySelector('iframe.responsive-iframe'); let e = f; for (let i = 0; i < 3; i++) e = e.parentElement; return e.outerHTML; });
  console.log(html.replace(/\s+/g, ' ').slice(0, 5000));
  await b.close();
})();
