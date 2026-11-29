// Plays the free-play demo: play.js <link> <out> <spins> <lines to drop> ; PNG frames three per spin.
const { chromium } = require('playwright');
const [link, out, spins, drop] = [process.argv[2], process.argv[3], Number(process.argv[4]), Number(process.argv[5] || 0)];
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' })).newPage();
  const shot = (n) => p.screenshot({ path: `${out}/${n}.png` }).catch(() => {});
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  for (let i = 0; i < 40; i++) { await p.waitForTimeout(2000); if (p.frames().some(f => /launcher\.html/.test(f.url()))) break; }
  await p.waitForTimeout(25000);
  await shot('00-sound');
  await p.mouse.click(640, 362); await p.waitForTimeout(6000);
  await shot('01-base');
  for (let i = 0; i < drop; i++) { await p.mouse.click(168, 650); await p.waitForTimeout(350); }
  if (drop) await shot('01-lines');
  for (let i = 1; i <= spins; i++) {
    const n = String(i).padStart(3, '0');
    await p.mouse.click(632, 643);
    await p.waitForTimeout(700); await shot(`s${n}-a`);
    await p.waitForTimeout(2600); await shot(`s${n}-b`);
    await p.waitForTimeout(2600); await shot(`s${n}-c`);
    await p.waitForTimeout(1300);
  }
  await b.close();
})();
