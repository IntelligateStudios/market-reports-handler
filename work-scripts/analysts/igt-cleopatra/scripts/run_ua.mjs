// One demo link to a Games AI art run: capture, extract, assemble, measure, sheets, report.
//
//   node tools/run.mjs "<demo link>" --provider <provider> --game "<Game name>" [--requested "<who, day: words>"] [--wait 40]
//                      [--viewport 1280x720] [--spins 8] [--clicks "x,y x,y"] [--spin "x,y"] [--spin-wait 4.5]
//
// The second line's flags go to capture.mjs unchanged (see its opening comment).
//
// Makes runs/<YYYY-MM-DD>-<HHMM>-<provider>-<game>/ (UTC, every execution a new folder), writes its
// run.json and runs the six steps in order. The analysis (analysis/*.json) is written afterwards by whoever
// reads the sheets; build_report.py is then run again. See README.md.
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = '/home/user/Games-AI-art/tools';
const args = process.argv.slice(2);
const flag = (name, fallback) => {
  const at = args.indexOf('--' + name);
  if (at < 0) return fallback;
  const value = args[at + 1];
  args.splice(at, 2);
  return value;
};
const provider = flag('provider');
const game = flag('game');
const requested = flag('requested', '');
const wait = flag('wait', '40');
const passed = ['viewport', 'spins', 'clicks', 'spin', 'spin-wait'].flatMap((name) => {
  const value = flag(name);
  return value === undefined ? [] : ['--' + name, value];
});
const link = args[0];
if (!link || !provider || !game) {
  console.error('usage: run.mjs "<demo link>" --provider <provider> --game "<Game name>" [--requested "…"] [--wait 40]');
  process.exit(2);
}
if (/[?&](mgckey|token|session|sessionid|jwt)=/i.test(link)) {
  console.error('The link carries a session key. Give the demo link without it.');
  process.exit(2);
}
const slug = (text) =>
  text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');
const now = new Date().toISOString();
const stamp = now.slice(0, 10) + '-' + now.slice(11, 16).replace(':', '');
const id = `${stamp}-${slug(provider)}-${slug(game)}`;
const run = path.join(here, '..', 'runs', id);
fs.mkdirSync(run, { recursive: true });
fs.writeFileSync(
  path.join(run, 'run.json'),
  JSON.stringify(
    {
      id,
      stamp,
      game,
      provider,
      slug: `${slug(provider)}-${slug(game)}`,
      started: now,
      requested,
      source: { demo: 'the provider’s free-play demo (play money)', url: link },
    },
    null,
    2,
  ) + '\n',
);
const step = (label, command, argv) => {
  console.log('\n— ' + label);
  execFileSync(command, argv, { stdio: 'inherit' });
};
const py = (file) => ['-I', path.join(here, file), run];
step('capture', process.execPath, ['/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/igt-cleopatra/scripts/capture_ua.mjs', link, run, '--wait', wait, ...passed]);
step('extract', 'python3', py('extract.py'));
step('assemble skeletons', 'python3', py('render_spine.py'));
step('measure', 'python3', py('measure.py'));
step('sheets', 'python3', py('sheets.py'));
step('art package', 'python3', py('build_package.py'));
step('report', 'python3', py('build_report.py'));
console.log('\nrun:', path.relative(process.cwd(), run));
console.log('next: add real game screens (add_game_screens.py), read the sheets and write analysis/*.json, then run build_package.py and build_report.py again');
