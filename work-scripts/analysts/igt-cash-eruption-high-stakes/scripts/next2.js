// Presses next.io's "Play Demo for Free" control by selector; prints frames, new pages and non-next.io document requests.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 } });
  const p = await ctx.newPage();
  const clean = u => (u || '').replace(/IGTGSRID=[^&?#/]+/g, 'IGTGSRID=X').replace(/([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi, '$1X');
  ctx.on('page', np => console.log('new page', clean(np.url())));
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  p.on('request', r => { if (['document', 'xhr', 'fetch'].includes(r.resourceType()) && !/google|facebook|doubleclick|clarity|hotjar|cookie/i.test(r.url())) console.log(r.resourceType(), clean(r.url()).slice(0, 300)); });
  const el = await p.$('.playable-demo-play');
  await el.scrollIntoViewIfNeeded();
  await el.click({ timeout: 5000, force: true }).then(() => console.log('clicked')).catch(e => console.log('fail', e.message.slice(0, 200)));
  await p.waitForTimeout(30000);
  for (const f of p.frames()) console.log('frame', clean(f.url()).slice(0, 600));
  await p.screenshot({ path: process.argv[3] });
  await b.close();
})();
