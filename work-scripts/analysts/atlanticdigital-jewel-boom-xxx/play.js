// Plays the public demo: spins with Space, logs each spin's result from the server's answer, saves frames.
// node play.js <out dir> <spins>
const { chromium } = require('playwright');
const fs = require('fs');
const [out, nSpins] = [process.argv[2], Number(process.argv[3] || 60)];
const LINK = 'https://demo.playzido.com/?language=en&ccy=GBP&mode=demoplay&host=demo-host&game=jewelboomxxxrtp94&variant=standard';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const log = [];
  let last = null;
  p.on('response', async (r) => {
    if (!/\/game\/\d+|\/gameplay\//.test(r.url())) return;
    try { const j = await r.json(); if (j.engine && j.engine.gamestate) last = j.engine.gamestate; } catch {}
  });
  const shot = async (name) => { await p.screenshot({ path: `${out}/${name}.png` }); };
  await p.goto(LINK, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(60000);
  await shot('00-sound');
  await p.mouse.click(810, 365); await p.waitForTimeout(2500);
  await shot('01-intro');
  await p.mouse.click(640, 500); await p.waitForTimeout(6000);
  await shot('02-rest');
  for (let i = 1; i <= nSpins; i++) {
    last = null;
    const n = String(i).padStart(2, '0');
    await p.keyboard.press('Space');
    if (i <= 2) { await p.waitForTimeout(700); await shot(`s${n}-a`); }
    for (let t = 0; t < 40 && !last; t++) await p.waitForTimeout(250);
    const g = last || {};
    const special = Object.keys(g).filter((k) => /jack|bonus|nudge|collect|diamond|respin/i.test(k));
    const odd = g.reelType !== 'bg1' || g.action !== 'spin' || special.length;
    await p.waitForTimeout(3200);
    await shot(`s${n}-b`);
    const entry = { spin: i, win: g.win, wins: (g.wins || []).length, view: g.view, reelType: g.reelType, action: g.action, mult: g.multiplierGrid, special: special.map((k) => [k, g[k]]) };
    if (g.win > 0 || odd || JSON.stringify(g.view || '').includes('"')) {
      await p.waitForTimeout(1800); await shot(`s${n}-c`);
    }
    if (g.win >= 10 || odd) {
      entry.full = g;
      for (let k = 0; k < 14; k++) { await p.waitForTimeout(2500); await shot(`s${n}-f${String(k).padStart(2, '0')}`); }
    } else if (g.win > 0) await p.waitForTimeout(2500);
    log.push(entry);
    console.log(JSON.stringify(entry).slice(0, 600));
    fs.writeFileSync(`${out}/log.json`, JSON.stringify(log, null, 1));
  }
  await p.waitForTimeout(3000);
  await shot('90-after');
  for (const [name, x, y] of [['91-gear', 1170, 137], ['92-coins', 1166, 455]]) {
    await p.mouse.click(x, y); await p.waitForTimeout(3000); await shot(name);
    await p.keyboard.press('Escape'); await p.waitForTimeout(1500); await shot(name + '-esc');
  }
  await b.close();
})();
