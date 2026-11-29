// Play the demo by a list of steps: node drive.js <outdir> '<json steps>'   steps: {c:[x,y]} {w:seconds} {s:"name"} {k:"Space"}
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
  const steps = JSON.parse(process.argv[3]);
  const link = fs.readFileSync(__dirname + '/link.txt', 'utf8').trim();
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1920, height: 1080 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto(link, { waitUntil: 'load', timeout: 120000 }).catch(e => console.log(e.message));
  for (const st of steps) {
    if (st.c) await p.mouse.click(st.c[0], st.c[1]);
    if (st.wheel) { await p.mouse.move(960,600); await p.mouse.wheel(0, st.wheel); }
    if (st.k) await p.keyboard.press(st.k);
    if (st.w) await p.waitForTimeout(st.w * 1000);
    if (st.s) { await p.screenshot({ path: `${out}/${st.s}.png`, timeout: 120000 }).catch(e => console.log('no shot', st.s)); console.log('shot', st.s); }
  }
  await b.close();
})();
