// Drives one free-play session from a command file: each new line of <dir>/cmd.txt is run in order.
// shot <name> | click x y | key <Key> | wait <ms> | wheel dy | quit
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const url = process.argv[2], dir = process.argv[3];
  const t0 = Date.now(); const T = () => ((Date.now()-t0)/1000).toFixed(0).padStart(4);
  const log = (...a) => fs.appendFileSync(dir + '/log.txt', T() + ' ' + a.join(' ') + '\n');
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  let phase = '', frames = 0;
  p.on('console', m => { const t = m.text();
    const ph = /activePhase: (\w+)/.exec(t); if (ph) { frames++; if (ph[1] !== phase) { phase = ph[1]; log('preloader phase', phase, 'frame', frames); } return; }
    if (/Comms Manager|fatalError|Disconnected|Game Loop|gameReadyToPlay|State|state/.test(t) && !/token|session/i.test(t)) log('LOG', t.replace(/background:[^;]*; color: #?\w+;?/g,'').slice(0,160)); });
  p.on('websocket', ws => { log('WS open', ws.url().split('?')[0]); ws.on('close', () => log('WS closed', ws.url().split('?')[0])); });
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 90000 });
  log('opened');
  let done = 0;
  for (;;) {
    const lines = fs.existsSync(dir + '/cmd.txt') ? fs.readFileSync(dir + '/cmd.txt', 'utf8').split('\n').filter(Boolean) : [];
    if (done >= lines.length) { await p.waitForTimeout(500); continue; }
    const [c, a, b2] = lines[done++].trim().split(/\s+/);
    try {
      if (c === 'shot') await p.screenshot({ path: `${dir}/${a}.png` });
      else if (c === 'click') await p.mouse.click(Number(a), Number(b2));
      else if (c === 'move') await p.mouse.move(Number(a), Number(b2));
      else if (c === 'key') await p.keyboard.press(a);
      else if (c === 'wait') await p.waitForTimeout(Number(a));
      else if (c === 'wheel') await p.mouse.wheel(0, Number(a));
      else if (c === 'quit') break;
      log('did', c, a || '', b2 || '');
    } catch (e) { log('ERR', c, String(e).slice(0, 120)); }
  }
  await b.close(); log('closed');
})();
