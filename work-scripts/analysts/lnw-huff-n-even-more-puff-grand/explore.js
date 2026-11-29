// Open the demo, wait in steps with screenshots, then run "x,y" clicks from argv; logs response counts.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const t0 = Date.now(); const T = () => ((Date.now() - t0) / 1000).toFixed(0).padStart(3);
  let n = 0, bytes = 0, last = '';
  p.on('response', async r => { n++; last = r.url().split('?')[0].slice(-70); if (/gdm/.test(r.url())) console.log(T(), 'gdm', r.status()); });
  await p.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 });
  const waits = Number(process.argv[3]);
  let k = 0;
  const shot = async (name) => { await p.screenshot({ path: `ex/${String(++k).padStart(2, '0')}-${name}.png`, timeout: 120000 }).catch(e => console.log('shot', e.message.slice(0, 60))); console.log(T(), 'shot', k, name, 'responses', n, last); };
  for (let i = 0; i < waits; i++) { await p.waitForTimeout(30000); await shot('wait'); }
  for (const a of process.argv.slice(4)) { const [x, y, w] = a.split(',').map(Number); await p.mouse.click(x, y); await p.waitForTimeout((w || 4) * 1000); await shot(`click-${x}-${y}`); }
  await b.close();
})();
