// Screenshot a local report at desktop and phone width: look.js <report.html> <out prefix>
const { chromium } = require('playwright');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [w, h, tag] of [[1280, 900, 'desk'], [390, 844, 'phone']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + file, { waitUntil: 'load' });
    await p.waitForTimeout(1500);
    const m = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, sh: document.documentElement.scrollHeight, broken: [...document.images].filter((i) => i.complete && i.naturalWidth === 0).map((i) => i.getAttribute('src')).slice(0, 5), imgs: document.images.length }));
    console.log(tag, JSON.stringify(m));
    await p.screenshot({ path: `${out}-${tag}-top.png` });
    await p.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight * 0.35));
    await p.waitForTimeout(800);
    await p.screenshot({ path: `${out}-${tag}-mid.png` });
    await p.close();
  }
  await b.close();
})();
