const { chromium } = require('playwright');
const link = process.argv[2], out = process.argv[3];
const steps = process.argv.slice(4); // "x,y,waitms,name"
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  for (let i = 0; i < 40; i++) { await p.waitForTimeout(2000); if (p.frames().some(f => /launcher\.html/.test(f.url()))) break; }
  await p.waitForTimeout(20000);
  await p.screenshot({ path: `${out}/00.png` });
  for (const s of steps) {
    const [x, y, w, n] = s.split(',');
    if (x !== '-') await p.mouse.click(Number(x), Number(y));
    await p.waitForTimeout(Number(w));
    await p.screenshot({ path: `${out}/${n}.png` });
  }
  await b.close();
})();
