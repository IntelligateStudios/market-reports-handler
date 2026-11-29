// Plays the demo: node play.cjs <link file> <out dir> <spins> <sidebet 0|1>
const { chromium } = require('playwright');
const fs = require('fs');
const link = fs.readFileSync(process.argv[2], 'utf8').trim();
const out = process.argv[3];
const spins = Number(process.argv[4] || 40);

fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const path = require('path');
  p.on('response', async (r) => {
    try {
      const u = new URL(r.url());
      if (!/\/Games\/BP_FrankensteinsFortune95\//.test(u.pathname) || !/\.(png|jpe?g|webp|json|atlas|xml)$/i.test(u.pathname) || r.status() !== 200) return;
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
  await p.mouse.click(617, 660);
  await p.waitForTimeout(6000);
  await shot('001-base');
  const sideAt = Number(process.argv[5] || 0); // the spin after which the side bet ("increased bonus chance") is switched on; 0 = never
  const popup = async () => {
    for (const f of p.frames()) {
      try { if (await f.locator('text=FASTER PLAY').count()) { await p.mouse.click(899, 200); await p.waitForTimeout(1500); console.log('closed Faster Play'); return; } } catch (e) {}
    }
  };
  for (let i = 1; i <= spins; i++) {
    const n = String(i).padStart(3, '0');
    await popup();
    if (sideAt && i === sideAt) { await p.mouse.click(1185, 262); await p.waitForTimeout(2500); await shot(`s${n}-0-sidebet`); }
    await p.keyboard.press('Space');
    await p.waitForTimeout(700);
    await shot(`s${n}-a`);
    await p.waitForTimeout(2600);
    await shot(`s${n}-b`);
    await p.waitForTimeout(2600);
    await shot(`s${n}-c`);
    console.log('spin', i, new Date().toISOString());
  }
  await b.close();
})();
