// Open a Slotslaunch page, press Free Play, wait, optionally click in the middle of the game frame, screenshot the frame element.
const { chromium } = require('playwright');
(async () => {
  const [url, waitMs, out, clicks] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(3000);
  await p.click('button.js-free-play', { timeout: 5000 });
  await p.waitForTimeout(Number(waitMs));
  const fr = p.frames().find(f => !/slotslaunch\.com/.test(f.url()) && /^https/.test(f.url()));
  console.log('frame', fr ? fr.url().split('?')[0] : 'none');
  const el = fr ? await fr.frameElement() : null;
  const shot = async (n) => { if (el) await el.screenshot({ path: out.replace('.png', `-${n}.png`) }); else await p.screenshot({ path: out.replace('.png', `-${n}.png`) }); };
  await shot(1);
  if (el && clicks) { const bb = await el.boundingBox(); for (let i = 0; i < Number(clicks); i++) { await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await p.waitForTimeout(6000); } await shot(2); }
  if (fr) { const t = await fr.evaluate(() => document.title).catch(() => ''); console.log('title', t); }
  await b.close();
})();
