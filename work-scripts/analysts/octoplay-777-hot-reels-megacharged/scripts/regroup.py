# Reads <run>/manifest.json as tools/extract.py wrote it; rewrites each component's `atlasName` to an art group
# (the texture page ids `atlas`/`texture` stay, so extract.py's recut still works), rebuilds the frame
# sequences with extract.py's own add_sequences, fills each skeleton's animation lengths and writes it back.
import json, os, re, sys, importlib.util
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
RULES = [
 (r'^bg(Normal|Special|Frame)|^lazerSphereRay$|^projectRay$|^lightRaysA$', 'backgrounds'),
 (r'^seven|^bgSevenOutline$', 'background-sevens'),
 (r'^slotBg|^slotFrame|^tileGuide$|^glowSquare$|^fsLine$|^frameGlowSpecial$|^reelAnticipation(Highlight)?$|^winLineEnd$|^flameScanlines$', 'reel-board'),
 (r'^tile[1-4]$', 'symbols-fruit'),
 (r'^tile[5-9]$', 'symbols-sevens-and-crown'),
 (r'^tile10', 'symbol-wild'),
 (r'^tile11', 'symbol-free-spins'),
 (r'^tile\dEffect|^fireSeniors|^fireTileFreeSpins|^tileFreeSpinsFire', 'symbol-win-effects'),
 (r'^payout', 'paytable-panel'),
 (r'^jackpot', 'jackpot-panel'),
 (r'^winJackpot', 'jackpot-win'),
 (r'^win1|^winLineSum|^circularWhiteRays', 'win-tiers'),
 (r'^logoBurn', 'logo-burn'),
 (r'^logo', 'logo'),
 (r'^fireTransition|^fireLightning|^freeSpinsFireLoop|^flames|^reelAnticipationFire', 'fire'),
 (r'^effectElectricity', 'electricity'),
 (r'Diamond_|^coin777', 'gems-and-coins'),
]
def group(c):
    a, n = c['page'], c['name']
    if re.match(r'(main|preload)-90', a):
        for pat, g in RULES:
            if re.search(pat, n): return g
        return 'light-and-particles'
    if a in ('winTotalTxt','winTxt1','winTxt2','winTxt3'): return 'win-tiers'
    if a in ('bsLabelTxt','fsLabelTxt'): return 'feature-labels'
    if a in ('line','lineEnd'): return 'reel-board'
    if a in ('glow','burnGradient','displacement'): return 'light-and-particles'
    if re.match(r'tile\d+$', a): return 'help-symbol-pictures'
    if a == 'default': return 'help-logo'
    if a.startswith('featurebuy'): return 'buy-feature-card'
    for f, tag in (('UltraGold','cfd50|05a1c|b3ec3'),('UltraActive','b36ea|65576|d0d48'),('UltraInactive','13cd4|25b20|84263')):
        if re.search(tag, a): return f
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
NOT_SEQ = ('tile', 'winTxt', '20a', '20b', 'flareSpot', 'sevenDMLight', 'sevenMLLight', 'sevenUMLLights', 'sevenUMRLight', 'sevenURLight')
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
