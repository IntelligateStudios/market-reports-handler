// Step 1 of a Games AI art run: open a game's demo link in a browser and keep every art file it loads.
//
//   node tools/capture.mjs "<demo link>" <run dir> [--wait 40] [--viewport 1280x720] [--spins 8] [--audio]
//                          [--clicks "640,360 1100,650"] [--spin "1180,640"] [--spin-wait 4.5]
//
// --clicks: the points pressed, in order, to get from the loaded page into the game (an intro's close button,
// "continue", a sound question). Without it one click in the middle and one low in the frame are tried.
// --spin: where the spin button is, for a game that does not spin on Space. --spin-wait: seconds a spin takes.
// Look at screens/01-loaded.png and 02-main.png of a first try to find the points (a new provider's client).
//
// Writes <run dir>/raw/<host>/<path> (the files as the game's server sent them), raw/_index.json (what was kept,
// with each address free of session parameters), and screens/*.png (the game as it looks once loaded).
// A session key (Pragmatic Play's mgckey, any token= or session= parameter) is never written anywhere.
// Bundles that name textures they load later (Pragmatic Play's `res/<hash>.png`) are completed here, so the
// extraction sees every texture and not only the ones the first screen needed.
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const flag = (name, fallback) => {
  const at = args.indexOf('--' + name);
  if (at < 0) return fallback;
  const value = args[at + 1];
  args.splice(at, 2);
  return value;
};
const keepAudio = args.includes('--audio');
if (keepAudio) args.splice(args.indexOf('--audio'), 1);
const wait = Number(flag('wait', 40));
const spins = Number(flag('spins', 8));
const [vw, vh] = flag('viewport', '1280x720').split('x').map(Number);
const points = (text) => (text ? text.trim().split(/\s+/).map((p) => p.split(',').map(Number)) : null);
const clicks = points(flag('clicks', ''));
const spinAt = points(flag('spin', ''))?.[0];
const spinWait = Number(flag('spin-wait', 4.5));
const [link, runDir] = args;
if (!link || !runDir) {
  console.error('usage: capture.mjs "<demo link>" <run dir> [--wait 40] [--viewport 1280x720] [--spins 8] [--audio]');
  process.exit(2);
}

const SECRET = /([?&](?:mgckey|token|session|sessionid|sid|key|auth|jwt)=)[^&#]*/gi;
// IGT's client carries its session in the path instead (`;IGTGSRID=<id>`).
export const clean = (address) => address.replace(SECRET, '$1…').replace(/(;IGTGSRID=)[^/?#;]*/gi, '$1…');
const KEEP = /^(image\/|font\/|application\/(json|font|x-font|octet-stream|xml)|text\/(plain|xml))/i;
const KEEP_EXT = /\.(png|jpe?g|webp|avif|gif|svg|json|atlas|skel|fnt|xml|woff2?|ttf|otf|basis|ktx2?)$/i;
const AUDIO = /^audio\/|\.(mp3|ogg|m4a|wav)$/i;
const NOISE = /google|gtag|analytics|faro|collect|stats-collector|unpkg|doubleclick/i;

const rawDir = path.join(runDir, 'raw');
const screensDir = path.join(runDir, 'screens');
fs.mkdirSync(rawDir, { recursive: true });
fs.mkdirSync(screensDir, { recursive: true });

const index = [];
const saved = new Map();
function keep(address, type, body) {
  const u = new URL(address);
  const rel = path.join(u.host, decodeURIComponent(u.pathname).replace(/^\/+/, ''));
  if (rel.includes('..')) return;
  const file = path.join(rawDir, rel);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, body);
  const entry = {
    file: rel.split(path.sep).join('/'),
    url: clean(address),
    type,
    bytes: body.length,
    sha1: createHash('sha1').update(body).digest('hex'),
  };
  if (saved.has(entry.file)) index[saved.get(entry.file)] = entry;
  else saved.set(entry.file, index.push(entry) - 1);
}

const { chromium } = createRequire(import.meta.url)('playwright');
const browser = await chromium.launch();
const context = await browser.newContext({ viewport: { width: vw, height: vh }, userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36' });
const page = await context.newPage();
const jobs = [];
const keys = new Map();
page.on('response', (response) => {
  const address = response.url();
  if (!/^https?:/.test(address) || NOISE.test(address) || response.status() !== 200) return;
  const type = (response.headers()['content-type'] || '').split(';')[0];
  const pathname = new URL(address).pathname;
  if (AUDIO.test(type) || AUDIO.test(pathname)) {
    if (!keepAudio) return;
  } else if (!KEEP.test(type) && !KEEP_EXT.test(pathname)) return;
  if (/\.(do|js|css|html?)$/i.test(pathname) || /gameService|\.info$/.test(pathname)) return;
  keys.set(pathname.replace(/[^/]*$/, ''), new URL(address).search);
  jobs.push(
    response
      .body()
      .then((body) => keep(address, type, body))
      .catch(() => {}),
  );
});

console.log('opening', clean(link));
await page.goto(link, { waitUntil: 'load', timeout: 120000 }).catch((e) => console.log('load:', e.message));
await page.waitForTimeout(wait * 1000);
await Promise.all(jobs);
await page.screenshot({ path: path.join(screensDir, '01-loaded.png') });
// Most games wait behind a "continue" screen; one click in the middle and one low in the frame get past it.
for (const [x, y] of clicks || [
  [vw / 2, vh / 2],
  [vw / 2, vh * 0.86],
]) {
  await page.mouse.click(x, y).catch(() => {});
  await page.waitForTimeout(2500);
}
await page.waitForTimeout(6000);
await page.screenshot({ path: path.join(screensDir, '02-main.png') });
// The game in play: a few spins (most games spin on Space), a picture as the reels turn and one as they rest.
// These are real frames of the game, the reference for how its art looks whole; a full tour of its features
// (free spins, big wins, paytable) needs a played session, such as a Game-GDDs capture.
for (let n = 1; n <= spins; n++) {
  if (spinAt) await page.mouse.click(spinAt[0], spinAt[1]).catch(() => {});
  else await page.keyboard.press('Space').catch(() => {});
  await page.waitForTimeout(900);
  await page.screenshot({ path: path.join(screensDir, `spin-${String(n).padStart(2, '0')}-a-turning.png`) });
  await page.waitForTimeout(Math.max(0, spinWait * 1000 - 900));
  await page.screenshot({ path: path.join(screensDir, `spin-${String(n).padStart(2, '0')}-b-landed.png`) });
}
await Promise.all(jobs);

// Textures a bundle names but loads later: `"data":"res/<file>"` beside `"isInline":false`.
let late = 0;
const missing = [];
for (const entry of [...index]) {
  if (!entry.file.endsWith('.json')) continue;
  const text = fs.readFileSync(path.join(rawDir, entry.file), 'utf8');
  const dir = entry.file.replace(/[^/]*$/, '');
  for (const m of text.matchAll(/"(res\/[0-9a-f]{16,}\.(?:png|jpe?g|webp))"/g)) {
    const rel = dir + m[1];
    if (saved.has(rel) || missing.includes(rel)) continue;
    missing.push(rel);
  }
}
for (const rel of missing) {
  const [host, ...rest] = rel.split('/');
  const pathname = '/' + rest.join('/');
  const search = keys.get(pathname.replace(/res\/[^/]*$/, '')) || '';
  const address = 'https://' + host + pathname;
  const response = await context.request.get(address + search).catch(() => null);
  if (response && response.ok()) {
    keep(address, response.headers()['content-type'] || '', await response.body());
    late += 1;
  } else console.log('not served:', address);
}

fs.writeFileSync(
  path.join(rawDir, '_index.json'),
  JSON.stringify(
    {
      link: clean(link),
      title: await page.title().catch(() => ''),
      captured: new Date().toISOString(),
      viewport: [vw, vh],
      userAgent: await page.evaluate(() => navigator.userAgent).catch(() => ''),
      files: index,
    },
    null,
    1,
  ),
);
await browser.close();
const bytes = index.reduce((n, e) => n + e.bytes, 0);
console.log(`${index.length} files kept (${(bytes / 1e6).toFixed(1)} MB), ${late} of them loaded later by the game`);
