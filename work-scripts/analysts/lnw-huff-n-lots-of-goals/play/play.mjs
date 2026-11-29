// Plays the public free-play demo and takes screenshots on command. Reads command files from cmd/ (one command
// a line: click x y | shot name | wait seconds | spin n name [seconds] | quit), runs them in name order.
// Writes only screenshots: no address, no network data.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs';
import path from 'node:path';
const [link, dir, ua] = process.argv.slice(2);
const shots = path.join(dir, 'shots');
const cmd = path.join(dir, 'cmd');
const log = (m) => fs.appendFileSync(path.join(dir, 'log.txt'), new Date().toISOString().slice(11, 19) + ' ' + m + '\n');
const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: 1280, height: 720 }, userAgent: ua });
const page = await context.newPage();
const shot = async (name) => {
  await page.screenshot({ path: path.join(shots, name + '.png'), timeout: 120000 }).catch((e) => log('shot failed ' + e.message.slice(0, 80)));
  log('shot ' + name);
};
await page.goto(link, { waitUntil: 'load', timeout: 120000 }).catch((e) => log('load: ' + e.message.slice(0, 80)));
log('opened');
const started = Date.now();
let done = false;
while (!done && Date.now() - started < 75 * 60000) {
  const files = fs.readdirSync(cmd).filter((f) => f.endsWith('.txt')).sort();
  if (!files.length) {
    await page.waitForTimeout(1000);
    continue;
  }
  const file = path.join(cmd, files[0]);
  const lines = fs.readFileSync(file, 'utf8').split('\n').map((l) => l.trim()).filter(Boolean);
  fs.renameSync(file, file + '.done');
  for (const line of lines) {
    const p = line.split(/\s+/);
    if (p[0] === 'click') await page.mouse.click(Number(p[1]), Number(p[2])).catch(() => {});
    else if (p[0] === 'shot') await shot(p[1]);
    else if (p[0] === 'wait') await page.waitForTimeout(Number(p[1]) * 1000);
    else if (p[0] === 'spin') {
      for (let n = 1; n <= Number(p[1]); n++) {
        await page.mouse.click(1123, 375).catch(() => {});
        await page.waitForTimeout(1800);
        await shot(`${p[2]}-${String(n).padStart(2, '0')}-a`);
        await page.waitForTimeout(Number(p[3] || 5) * 1000);
        await shot(`${p[2]}-${String(n).padStart(2, '0')}-b`);
      }
    } else if (p[0] === 'quit') done = true;
    log('did ' + line);
  }
}
await browser.close();
log('closed');
