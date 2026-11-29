// Plays the public demo with Space and keeps the browser's own screencast frames (JPEG) with times,
// and each spin's result from the server's answer. node play2.js <out dir> <spins>
const { chromium } = require('playwright');
const fs = require('fs');
const [out, nSpins] = [process.argv[2], Number(process.argv[3] || 60)];
const LINK = 'https://demo.playzido.com/?language=en&ccy=GBP&mode=demoplay&host=demo-host&game=jewelboomxxxrtp94&variant=standard';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  const t0 = Date.now();
  const now = () => ((Date.now() - t0) / 1000).toFixed(1);
  const log = [];
  let last = null, on = false, lastKept = 0, count = 0;
  p.on('response', async (r) => {
    if (r.request().method() !== 'POST' || !/\/game\/\d+/.test(r.url())) return;
    try { const j = await r.json(); if (j.engine && j.engine.gamestate) last = j.engine.gamestate; } catch {}
  });
  const cdp = await ctx.newCDPSession(p);
  cdp.on('Page.screencastFrame', (f) => {
    cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
    const t = Date.now();
    if (!on || t - lastKept < 400) return;
    lastKept = t; count++;
    fs.writeFile(`${out}/frames/f${String(Math.round((t - t0) / 100)).padStart(6, '0')}.jpg`, Buffer.from(f.data, 'base64'), () => {});
  });
  await p.goto(LINK, { waitUntil: 'domcontentloaded', timeout: 90000 });
  await p.waitForTimeout(60000);
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 93, maxWidth: 1280, maxHeight: 720, everyNthFrame: 2 });
  on = true;
  await p.waitForTimeout(1500);
  await p.mouse.click(810, 365); await p.waitForTimeout(4000);
  await p.mouse.click(640, 500); await p.waitForTimeout(8000);
  for (let i = 1; i <= nSpins; i++) {
    last = null;
    const at = now();
    await p.keyboard.press('Space');
    for (let t = 0; t < 60 && !last; t++) await p.waitForTimeout(250);
    const g = last || {};
    const special = Object.keys(g).filter((k) => /jack|bonus|nudge|collect|diamond|respin|feature/i.test(k));
    const entry = { spin: i, at, answered: now(), win: g.win, view: g.view, reelType: g.reelType, action: g.action, mult: g.multiplierGrid, wins: (g.wins || []).map((w) => [w.winLine, w.symbols, w.winnings]), special: special.map((k) => [k, g[k]]) };
    const big = special.length || g.action !== 'spin' || g.win >= 15 || /[89]|1\d/.test(JSON.stringify(g.view || ''));
    if (big) entry.full = g;
    await p.waitForTimeout(big ? 45000 : g.win > 0 ? 8000 : 4500);
    entry.done = now();
    log.push(entry);
    console.log(JSON.stringify(entry).slice(0, 500));
    fs.writeFileSync(`${out}/log.json`, JSON.stringify(log, null, 1));
  }
  on = false;
  await p.waitForTimeout(2000);
  await p.screenshot({ path: `${out}/end.png` });
  console.log('frames', count);
  await b.close();
})();
