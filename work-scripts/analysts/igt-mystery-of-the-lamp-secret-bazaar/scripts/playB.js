// playB.js <link> <outdir> <spins>: free play at 1280x720, two frames a spin, then the paytable pages.
const { chromium } = require('playwright');
const [link, out, spins] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(35000);
  await p.mouse.click(586, 380);
  await p.waitForTimeout(24000);
  await p.mouse.click(1178, 356);
  await p.waitForTimeout(4000);
  let n = 0;
  const shot = async (tag) => p.screenshot({ path: `${out}/${String(n++).padStart(3, '0')}-${tag}.png` });
  for (let s = 1; s <= Number(spins); s++) {
    await p.mouse.click(1173, 430);
    await p.waitForTimeout(2600); await shot(`s${s}a`);
    await p.waitForTimeout(3200); await shot(`s${s}b`);
  }
  await p.waitForTimeout(6000);
  await p.mouse.click(1240, 12); await p.waitForTimeout(2500);
  await p.mouse.click(640, 159); await p.waitForTimeout(5000);
  for (let i = 0; i < 12; i++) { await shot(`pay${i}`); await p.mouse.move(640, 400); await p.mouse.wheel(0, 560); await p.waitForTimeout(1200); }
  await b.close();
})();
