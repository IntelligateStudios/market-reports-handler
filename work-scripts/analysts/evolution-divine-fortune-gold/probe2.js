const { chromium } = require('playwright');
const red = (u) => u.replace(/([?&;](?:params|JSESSIONID|token|session|sid|key|jwt)=)[^&#;]*/gi, '$1…').slice(0, 200);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage();
  p.on('response', r => { if (/evo-games|playin\.com\/embed/.test(r.url()) && r.request().resourceType() === 'document') console.log(r.status(), red(r.url()), r.headers()['server'] || ''); });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  if (process.argv[3]) { const el = await p.$(process.argv[3]); if (el) { await el.click({timeout:5000}).catch(e=>console.log('click failed')); } else console.log('no button'); }
  await p.waitForTimeout(25000);
  for (const f of p.frames()) console.log('frame', red(f.url()));
  await b.close();
})();
