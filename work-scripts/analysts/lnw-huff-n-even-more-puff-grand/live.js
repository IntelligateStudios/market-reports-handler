// A steerable session of the demo: reads commands appended to live/cmd.txt (click x y | shot name | key K | wait s | quit),
// writes screenshots to live/ and a log to live/log.txt. Reads the demo link from argv; writes nothing else.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
  const p = await ctx.newPage();
  const t0 = Date.now(); const T = () => ((Date.now() - t0) / 1000).toFixed(0).padStart(4);
  const log = (...a) => fs.appendFileSync('live/log.txt', T() + ' ' + a.join(' ') + '\n');
  let n = 0, last = '';
  p.on('response', r => { n++; last = r.url().split('?')[0].slice(-60); });
  p.on('requestfailed', r => log('FAILED', r.url().split('?')[0].slice(-80)));
  await p.goto(process.argv[2], { waitUntil: 'load', timeout: 120000 });
  log('loaded page');
  let done = 0, k = 0;
  const beat = setInterval(() => log('beat responses', n, last), 60000);
  for (;;) {
    const lines = fs.readFileSync('live/cmd.txt', 'utf8').split('\n').filter(Boolean);
    if (done >= lines.length) { await p.waitForTimeout(1000); continue; }
    const [c, ...a] = lines[done++].split(/\s+/);
    try {
      if (c === 'click') await p.mouse.click(+a[0], +a[1]);
      else if (c === 'key') await p.keyboard.press(a[0]);
      else if (c === 'wait') await p.waitForTimeout(+a[0] * 1000);
      else if (c === 'shot') await p.screenshot({ path: `live/${String(++k).padStart(3, '0')}-${a[0]}.png`, timeout: 180000 });
      else if (c === 'quit') break;
      log('did', c, a.join(' '), 'responses', n);
    } catch (e) { log('error', c, e.message.slice(0, 100)); }
  }
  clearInterval(beat);
  await b.close();
})();
