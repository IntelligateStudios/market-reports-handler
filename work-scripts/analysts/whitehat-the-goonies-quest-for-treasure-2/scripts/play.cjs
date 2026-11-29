// node play.cjs <link file> <out dir> <spins>  : plays the demo with Space, three frames a spin, and keeps art files loaded during play
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const link = fs.readFileSync(process.argv[2], 'utf8').trim();
const out = process.argv[3];
const spins = Number(process.argv[4] || 40);
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  p.on('response', async (r) => {
    try {
      const u = new URL(r.url());
      if (!/\/assets\//.test(u.pathname) || !/\.(png|jpe?g|webp|json|atlas|xml)$/i.test(u.pathname) || r.status() !== 200) return;
      const file = path.join(out, 'raw', u.host, u.pathname);
      if (fs.existsSync(file)) return;
      const body = await r.body();
      fs.mkdirSync(path.dirname(file), { recursive: true }); fs.writeFileSync(file, body);
    } catch (e) {}
  });
  const shot = async (n) => { try { await p.screenshot({ path: `${out}/${n}.png`, timeout: 20000 }); } catch (e) { console.log('shot failed', n); } };
  await p.goto(link, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(60000);
  await shot('000-intro');
  await p.mouse.click(640, 360); await p.waitForTimeout(4000);
  await shot('000-intro2');
  await p.mouse.click(640, 600); await p.waitForTimeout(6000);
  await p.mouse.click(640, 600); await p.waitForTimeout(5000); await shot('001-base');
  const popup = async () => {
    for (const f of p.frames()) {
      try { if (await f.locator('text=FASTER PLAY').count()) { await p.mouse.click(899, 200); await p.waitForTimeout(1500); console.log('closed Faster Play'); return; } } catch (e) {}
    }
  };
  for (let i = 1; i <= spins; i++) {
    const n = String(i).padStart(3, '0');
    await popup();
    await p.keyboard.press('Space');
    await p.waitForTimeout(700); await shot(`s${n}-a`);
    await p.waitForTimeout(2600); await shot(`s${n}-b`);
    await p.waitForTimeout(3600); await shot(`s${n}-c`);
    console.log('spin', i, new Date().toISOString());
  }
  await b.close();
})();
