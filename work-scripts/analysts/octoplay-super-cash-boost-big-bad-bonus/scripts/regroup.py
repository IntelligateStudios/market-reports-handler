# Reads <run>/manifest.json as tools/extract.py wrote it; rewrites each component's `atlasName` to an art group
# (the texture page ids `atlas`/`texture` stay, so extract.py's recut still works), rebuilds the frame
# sequences with extract.py's own add_sequences, fills each skeleton's animation lengths and writes it back.
import json, os, re, sys, importlib.util
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
RULES = [
 (r'^bg(Normal|Special)$', 'backgrounds'),
 (r'^chr|^characterExhale|^characterInhale', 'wolf'),
 (r'^slotBackground$|^slotFrame|^slotPig$|^divider$|^tileGuide$|^tile17$|^whiteSquare$', 'reel-board'),
 (r'^sector(Brick|Hay|Wood)Plate$', 'sector-plates'),
 (r'^sectors?(Brick|Hay|Wood)BoostLoop|^sectorSwapEffect|^sectorsWinWindStrike', 'sector-effects'),
 (r'^tile[1-5]$', 'symbols-letters'),
 (r'^tile[6-9]|^tileId9', 'symbols-tools'),
 (r'^tile1[0-2]', 'symbols-wild-pigs'),
 (r'^tile13', 'symbol-boost'),
 (r'^[tT]ile1[4-6]', 'symbols-houses'),
 (r'^jackpotSplash', 'jackpot-plates'),
 (r'^win\dSumPlate$|^win(Big|Mega|Super)Txt|^boards?$|^brick|^hay$|^flowers|^leaf', 'win-tiers'),
 (r'^logo|^default$', 'logo'),
 (r'^coinHeapBig$|^coinStack$|^progressCoin|^sceneCollectorExplosion|^counterPlate$|^spinCounterTxt|^fsCounter$', 'collector-and-counters'),
 (r'^coinPiggy', 'coin'),
 (r'^fsSplashFade$|^totalWinFade$', 'feature-labels'),
 (r'^butterflyParticle', 'butterflies'),
 (r'^smokeBurst|^transformEffect|^particleDust$', 'smoke-and-dust'),
]
def group(c):
    a, n = c['page'], c['name']
    if re.match(r'(main|preload)-90', a):
        for pat, g in RULES:
            if re.search(pat, n): return g
        return 'light-and-particles'
    if a == 'winTotalTxt': return 'win-tiers'
    if a in ('fsLabelTxt','fsSplashTxt'): return 'feature-labels'
    if a in ('line','lineEnd'): return 'reel-board'
    if a in ('glow','displacement'): return 'light-and-particles'
    if re.match(r'tile\d+$', a): return 'help-symbol-pictures'
    if a == 'default': return 'help-logo'
    if a.startswith('MarvinRoundYellow'): return 'MarvinRoundYellow'
    if a.startswith('MarvinRound') or re.match(r'[0-9a-f]{2}\.[0-9a-f]{10}$', a): return 'MarvinRound'
    return a
m = json.load(open(os.path.join(run, 'manifest.json')))
for c in m['components']:
    c.setdefault('page', c['atlasName']); c['atlasName'] = group({**c, 'page': c['page']}); c.pop('sequence', None)
# The shell's bitmap fonts list glyphs that live in files of their own (`file: dynamic/<code>.webp`, loaded only when a text needs them)
# with a frame of 0,0,w,h; extract.py cuts that out of the font's main page, which gives a piece of other glyphs. Those are dropped.
import glob
dyn = set()
for f in glob.glob(os.path.join(run, 'raw/*/apps/assets/main/assets/fonts-v2/*/*.json')):
    font = os.path.basename(os.path.dirname(f))
    for k, v in json.load(open(f))['frames'].items():
        if 'file' in v: dyn.add((font, k[:-4]))
before = len(m['components'])
m['components'] = [c for c in m['components'] if not ((c['atlasName'], c['name']) in dyn and c['page'].split('.')[0] == c['atlasName'])]
m['counts']['components'] = len(m['components']); m['droppedFontGlyphs'] = before - len(m['components'])
ex.add_sequences(m)
# Numbered names that are not animation frames: the symbols tile1..tile11, the win words, font glyph codes, light pieces of the background sevens, flare variants.
NOT_SEQ = tuple(sys.argv[2:])
drop = {q['id'] for q in m['sequences'] if q['name'] in NOT_SEQ}
m['sequences'] = [q for q in m['sequences'] if q['id'] not in drop]
for c in m['components']:
    if c.get('sequence') in drop: c.pop('sequence')
for s in m['spines']:
    sk = json.load(open(os.path.join(run, s['file'])))
    def longest(o):
        t = 0
        if isinstance(o, dict):
            if isinstance(o.get('time'), (int, float)): t = o['time']
            for v in o.values(): t = max(t, longest(v))
        elif isinstance(o, list):
            for v in o: t = max(t, longest(v))
        return t
    s['animations'] = [{'name': n, 'seconds': round(longest(a), 2)} for n, a in (sk.get('animations') or {}).items()]
m['counts']['sequences'] = len(m['sequences']); m['counts']['framesInSequences'] = sum(len(s['frames']) for s in m['sequences'])
m['regrouped'] = 'atlasName is an art group set by the analyst from the sprite names; `page` is the texture page each sprite was cut from (see the record).'
json.dump(m, open(os.path.join(run, 'manifest.json'), 'w'), indent=1)
import collections
print(collections.Counter(c['atlasName'] for c in m['components'])); print(m['counts'])
