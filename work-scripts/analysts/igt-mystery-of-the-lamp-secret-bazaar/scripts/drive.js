// drive.js <link> <outdir> step... ; steps: c:x,y  w:seconds  s:name  k:Key
const { chromium } = require('playwright');
const [link, out, ...steps] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
  await p.goto(link, { waitUntil: 'domcontentloaded' });
  for (const st of steps) {
    const [k, v] = [st[0], st.slice(2)];
    if (k === 'c') { const [x, y] = v.split(',').map(Number); await p.mouse.click(x, y); }
    else if (k === 'w') await p.waitForTimeout(Number(v) * 1000);
    else if (k === 's') await p.screenshot({ path: `${out}/${v}.png` });
    else if (k === 'k') await p.keyboard.press(v);
  }
  await b.close();
})();
