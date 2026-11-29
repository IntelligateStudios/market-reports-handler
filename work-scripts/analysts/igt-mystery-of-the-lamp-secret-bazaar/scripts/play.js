// play.js <link> <outdir> <spins>: plays the free-play demo at 1280x720 and saves a frame every ~2.5 s.
const { chromium } = require('playwright');
const [link, out, spins] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(45000);
  await p.mouse.click(586, 380);
  await p.waitForTimeout(28000);
  await p.screenshot({ path: `${out}/000-intro.png` });
  await p.mouse.click(1178, 356);
  await p.waitForTimeout(5000);
  await p.screenshot({ path: `${out}/001-main.png` });
  let n = 2;
  const shot = async (tag) => p.screenshot({ path: `${out}/${String(n++).padStart(3, '0')}-${tag}.png` });
  for (let s = 1; s <= Number(spins); s++) {
    await p.mouse.click(1173, 430);
    await p.waitForTimeout(1200); await shot(`s${s}a`);
    await p.waitForTimeout(2300); await shot(`s${s}b`);
    await p.waitForTimeout(2500); await shot(`s${s}c`);
    await p.waitForTimeout(2500); await shot(`s${s}d`);
  }
  await b.close();
})();
