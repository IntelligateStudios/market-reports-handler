// Opens the public Jewel Boom XXX demo (free play, no account) and then follows commands appended to a file, one
// per line: `click x y`, `wheel dy`, `key Name`, `wait ms`, `shot name`, `quit`. Screenshots go to <out dir>.
// node drive.js <out dir> <commands file>
const { chromium } = require('playwright');
const fs = require('fs');
const [out, cmds] = process.argv.slice(2);
const LINK = 'https://demo.playzido.com/?language=en&ccy=GBP&mode=demoplay&host=demo-host&game=jewelboomxxxrtp94&variant=standard';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36' });
  const p = await ctx.newPage();
  await p.goto(LINK, { waitUntil: 'domcontentloaded', timeout: 90000 });
  fs.writeFileSync(out + '/status.txt', 'opened ' + new Date().toISOString() + '\n');
  let done = 0;
  const t0 = Date.now();
  while (Date.now() - t0 < 25 * 60 * 1000) {
    const lines = fs.existsSync(cmds) ? fs.readFileSync(cmds, 'utf8').split('\n').filter(Boolean) : [];
    if (done >= lines.length) {
      await p.waitForTimeout(1000);
      continue;
    }
    const [c, a, b2] = lines[done++].trim().split(/\s+/);
    try {
      if (c === 'click') await p.mouse.click(Number(a), Number(b2));
      else if (c === 'wheel') {
        await p.mouse.move(640, 400);
        await p.mouse.wheel(0, Number(a));
      } else if (c === 'key') await p.keyboard.press(a);
      else if (c === 'wait') await p.waitForTimeout(Number(a));
      else if (c === 'shot') await p.screenshot({ path: `${out}/${a}.png` });
      else if (c === 'quit') break;
      fs.appendFileSync(out + '/status.txt', `done ${done}: ${c} ${a || ''} ${b2 || ''} at ${Math.round((Date.now() - t0) / 1000)}s\n`);
    } catch (e) {
      fs.appendFileSync(out + '/status.txt', `error ${done}: ${String(e).slice(0, 200)}\n`);
    }
  }
  await b.close();
  fs.appendFileSync(out + '/status.txt', 'closed\n');
})();
