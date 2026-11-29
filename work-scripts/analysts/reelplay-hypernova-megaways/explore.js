const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const link = fs.readFileSync(process.argv[2], 'utf8').trim();
  const out = process.argv[3]; fs.mkdirSync(out, { recursive: true });
  const steps = process.argv.slice(4); // "x,y,waitsec" or "shot"
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(40000);
  await p.screenshot({ path: out + '/00.png' });
  let i = 1;
  for (const s of steps) {
    const [x, y, w] = s.split(',').map(Number);
    await p.mouse.click(x, y);
    await p.waitForTimeout((w || 3) * 1000);
    await p.screenshot({ path: out + '/' + String(i++).padStart(2, '0') + '.png' });
  }
  await b.close();
})();
