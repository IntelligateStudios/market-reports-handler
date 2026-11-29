// Plays the public demo with Space; one or two PNG frames per spin; logs each spin's result from the server's answer.
// node play3.js <out dir> <spins>
const { chromium } = require('playwright');
const fs = require('fs');
const [out, nSpins] = [process.argv[2], Number(process.argv[3] || 50)];
const LINK = 'https://demo.playzido.com/?language=en&ccy=GBP&mode=demoplay&host=demo-host&game=jewelboomxxxrtp94&variant=standard';
const BASE = ['stake', 'totalStake', 'win', 'action', 'currentPlay', 'currentWinnings', 'totalWinnings', 'freespinWinnings', 'numFreeSpins', 'stakePerLine', 'selectedWinLines', 'stopList', 'view', 'wins', 'gameVersion', 'baseStake', 'reelSetIndex', 'reelType', 'visibleSymbols', 'previousRoundWin', 'multiplierGrid'];
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const t0 = Date.now();
  const now = () => Math.round((Date.now() - t0) / 1000);
  const log = [];
  let last = null;
  p.on('response', async (r) => {
    if (r.request().method() !== 'POST' || !/\/game\/\d+/.test(r.url())) return;
    try { const j = await r.json(); if (j.engine && j.engine.gamestate) last = j.engine.gamestate; } catch {}
  });
  const shot = async (name) => { await p.screenshot({ path: `${out}/${name}.png` }); };
  await p.goto(LINK, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(60000);
  await shot('00-sound');
  await p.mouse.click(810, 365); await p.waitForTimeout(3000);
  await shot('01-intro');
  await p.mouse.click(640, 500); await p.waitForTimeout(8000);
  await shot('02-rest');
  for (let i = 1; i <= nSpins; i++) {
    last = null;
    const n = String(i).padStart(2, '0');
    const at = now();
    await p.keyboard.press('Space');
    for (let t = 0; t < 100 && !last; t++) await p.waitForTimeout(250);
    const g = last || {};
    const extra = Object.keys(g).filter((k) => !BASE.includes(k));
    const odd = extra.length > 0 || (g.action && g.action !== 'spin');
    const entry = { spin: i, at, answered: now(), win: g.win, view: g.view, reelType: g.reelType, action: g.action, mult: g.multiplierGrid, wins: (g.wins || []).map((w) => [w.winLine, w.symbols, w.winnings, w.wildMultiplier]), extra };
    if (!last) { await shot(`s${n}-noanswer`); await p.mouse.click(550, 425); await p.waitForTimeout(2500); }
    else {
      await p.waitForTimeout(9000);
      await shot(`s${n}-a`);
      await p.waitForTimeout(g.win > 0 || odd ? 2000 : 5000);
      if (g.win > 0 || odd) { await shot(`s${n}-b`); await p.waitForTimeout(3000); await shot(`s${n}-c`); }
    }
    if (odd || g.win >= 20) {
      entry.full = g;
      for (let k = 0; k < 24; k++) {
        await p.waitForTimeout(2500); await shot(`s${n}-f${String(k).padStart(2, '0')}`);
        if (k >= 16 && k % 2 === 0) await p.keyboard.press('Space');
      }
    }
    entry.done = now();
    log.push(entry);
    console.log(JSON.stringify(entry).slice(0, 700));
    fs.writeFileSync(`${out}/log.json`, JSON.stringify(log, null, 1));
  }
  await p.waitForTimeout(4000);
  await shot('90-after');
  await p.mouse.click(1170, 137); await p.waitForTimeout(4000); await shot('91-gear');
  await b.close();
})();
