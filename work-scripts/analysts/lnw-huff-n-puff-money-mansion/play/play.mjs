// Plays the public free-play demo by commands appended to cmds.txt: "shot <name>", "click x y", "wait s", "quit".
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
import path from 'node:path';
const dir = path.dirname(new URL(import.meta.url).pathname);
const link = process.argv[2];
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36';
const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1280, height: 720 }, userAgent: UA });
const page = await context.newPage();
const log = (m) => fs.appendFileSync(path.join(dir, 'log.txt'), new Date().toISOString() + ' ' + m + '\n');
await page.goto(link, { waitUntil: 'load', timeout: 120000 }).catch((e) => log('load: ' + e.message));
log('opened');
let done = 0;
for (;;) {
  const lines = fs.existsSync(path.join(dir, 'cmds.txt')) ? fs.readFileSync(path.join(dir, 'cmds.txt'), 'utf8').split('\n').filter(Boolean) : [];
  if (done >= lines.length) {
    await page.waitForTimeout(500);
    continue;
  }
  const [c, a, b] = lines[done++].split(' ');
  try {
    if (c === 'shot') await page.screenshot({ path: path.join(dir, 'shots', a + '.png'), timeout: 180000 });
    else if (c === 'click') await page.mouse.click(Number(a), Number(b));
    else if (c === 'move') await page.mouse.move(Number(a), Number(b));
    else if (c === 'wait') await page.waitForTimeout(Number(a) * 1000);
    else if (c === 'quit') break;
    log('done ' + c + ' ' + (a || '') + ' ' + (b || ''));
  } catch (e) {
    log('failed ' + c + ' ' + e.message.split('\n')[0]);
  }
}
await browser.close();
log('closed');
