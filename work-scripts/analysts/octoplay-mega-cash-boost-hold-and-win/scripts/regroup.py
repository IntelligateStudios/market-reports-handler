# Reads <run>/manifest.json as tools/extract.py wrote it; rewrites each component's `atlasName` to an art group
# (the texture page ids `atlas`/`texture` stay, so extract.py's recut still works), rebuilds the frame
# sequences with extract.py's own add_sequences, fills each skeleton's animation lengths and writes it back.
import json, os, re, sys, importlib.util
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
RULES = [
 (r'^bg|^rombNeon$|^roundBeam', 'backgrounds'),
 (r'^tile15$|^slotFrame|^slotDivider|^slotArrow|^tileGuide$|^glowSquare$|^whiteSquare$|^winLine_', 'reel-board'),
 (r'^tile[1-5](Add)?$', 'symbols-royals'),
 (r'^tile[6-9](Back|Front)', 'symbols-fruit'),
 (r'^tile10', 'symbol-wild'),
 (r'^tile1[125]', 'symbols-boost'),
 (r'^tile14|^diamond(Blue|Gold|Red)_|^tileDiamondShadow', 'symbols-diamonds'),
 (r'^logo', 'logo'),
 (r'^cashPlate', 'cash-plates'),
 (r'^jackpo[rt]Splash', 'jackpot-splash'),
 (r'^jackpot(Grand|Major|Mega|Mini|Minor|Super)', 'jackpot-panel'),
 (r'^progressBar|^counterFrame$|^count\d$', 'diamond-meter'),
 (r'^win[1-3]Txt|^winGlow$|^circularWhiteRays|^totalWinFade$|^payoutWin_|^coin_', 'win-tiers'),
 (r'[Ll]ightning|^boltHitEffect|^jackpotArrowEffect', 'lightning'),
]
def group(c):
    a, n = c['page'], c['name']
    if a.startswith('main-90'):
        for pat, g in RULES:
            if re.search(pat, n): return g
        return 'light-and-sparks'
    if a in ('bonusSplashLabelTxt','bonusSplashTxt','jackpotCounterSplashTxt','rewardTxt'): return 'feature-splashes'
    if a == 'winTotalTxt': return 'win-tiers'
    if a in ('line','lineEnd'): return 'reel-board'
    if a == 'glow': return 'light-and-sparks'
    if re.match(r'tile\d+$', a): return 'shared-tile0' if a == 'tile0' else 'help-symbol-pictures'
    if a == 'default': return 'help-logo'
    if a.startswith('Anton') or a.startswith('58.'): return 'font-anton'
    return a
m = json.load(open(os.path.join(run, 'manifest.json')))
for c in m['components']:
    c.setdefault('page', c['atlasName']); c['atlasName'] = group(c); c.pop('sequence', None)
ex.add_sequences(m)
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
