// Presses the placeholder's button on the Slotslaunch page and prints the frames and what the game frame shows.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  const el = await p.$('button.slaunch-game');
  await el.scrollIntoViewIfNeeded();
  await el.click({ timeout: 5000 }).then(() => console.log('clicked')).catch(e => console.log('fail', e.message.slice(0, 200)));
  await p.waitForTimeout(30000);
  const clean = u => u.replace(/IGTGSRID=[^&?#/]+/g, 'IGTGSRID=X').replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1X');
  for (const f of p.frames()) { console.log('frame', clean(f.url()).slice(0, 600)); if (f !== p.mainFrame()) console.log(' text:', (await f.evaluate(() => document.body.innerText).catch(() => '')).slice(0, 300)); }
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
