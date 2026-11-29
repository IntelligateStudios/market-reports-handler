# Blueprint Gaming's client ships loose pictures in folders, not atlas pages. This reads <run>/manifest.json as
# tools/extract.py wrote it (one "atlas" per picture), gives each component an art group as `atlasName` from the
# folder and the file name (the folder is kept in `folder`, the old name in `page`), cuts the three brain-jar
# Spine 4 atlases (`bounds:x,y,w,h`, `rotate:90`) into their regions, re-cuts every component to
# components/<group>/<name>.png, rebuilds frame sequences with extract.py's add_sequences, fills each
# skeleton's animation lengths and the pictures it names, and writes the manifest back.
import json, os, re, sys, shutil, collections, importlib.util
from PIL import Image
run = sys.argv[1]
spec = importlib.util.spec_from_file_location('extract', '/home/user/Games-AI-art/tools/extract.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
m = json.load(open(os.path.join(run, 'manifest.json')))
if m.get('regrouped'): sys.exit('already regrouped: run extract.py first')
tex = {t['id']: t for t in m['textures']}
def folder_of(t):
    p = t['pack']
    return p.split('/100/en', 1)[1].strip('/') if '/100/en' in p else 'shell/' + p.split('/')[-1]
def group(folder, n):
    f = folder
    if f == '' or f == 'initial':
        if 'logo' in n: return 'logo'
        if n == 'app_reel': return 'reel-board'
        if n.startswith('pot_particle'): return 'brain-jar-labels-and-particles'
    if f == 'initial/backgrounds': return 'main-background'
    if f == 'initial/brain_pot_upgrade':
        mm = re.match(r'brain_pots_(red|green|blue)', n)
        return f'brain-jar-{mm.group(1)}' if mm else 'brain-jar-labels-and-particles'
    if f == 'initial/intro_popup': return 'intro-popup'
    if f == 'initial/pot_anim': return 'jackpot-plates'
    if f == 'initial/reel_anim': return 'reel-electric-frame'
    if f.startswith('initial/symbols'):
        k = re.match(r'(?:1x)?sym(\d\d)', n)
        if not k: print('odd name in symbols:', n); return 'unsorted-symbols'
        return symgroup(int(k.group(1)))
    if f.startswith('winbox'): return 'win-boxes'
    if f.startswith('big_win'): return 'big-win-font' if n == 'big_win_font' else 'big-win'
    if n == 'cash_font' and f.startswith('powertime'): return 'power-play-cash-font'
    if f == 'coin_trail': return 'feature-counters-and-coin'
    if f == 'features': return 'feature-counters-and-coin'
    if n.endswith('_font'): return 'bonus-fonts'
    if f.startswith('congrats'): return 'bonus-congratulations'
    if f == 'features/big_money': return 'big-money-pick'
    if f == 'features/cash_trail/cash_trail_popup': return 'cash-trail-intro'
    if f.startswith('features/cash_trail/trail_counter') or f == 'features/cash_trail/trail_ui': return 'cash-trail-counter'
    if f == 'features/cash_trail/trail_feature': return 'cash-trail-scene'
    if f == 'features/fs_intro_popup': return 'frankie-spins-intro'
    if f == 'features/fortune_spins/bonus_popup': return 'frankie-spins-popups'
    if f.startswith('modifiers/modifier_dynamite_blast'): return 'potion-modifier'
    if f == 'features/fortune_spins':
        if n.startswith('fs_fgs_'): return 'frankie-spins-figure'
        if n.startswith('frankenstein_giant_symbol'): return 'frankie-giant-collect'
        if n.startswith('level_up_meters'): return 'frankie-spins-level-meter'
        return 'frankie-spins-board'
    if f.startswith('features/fortune_spins/'): return 'frankie-spins-symbols'
    if f.startswith('modifiers/modifier_intro'): return 'its-alive-modifier'
    if f.startswith('powertime'):
        return 'power-play-cash-font' if n == 'cash_font' else 'power-play-and-bonus-wheel'
    if f.startswith('side_bet'): return 'side-bet-font' if n == 'side_bet_font' else 'side-bet-panel'
    if f == 'transition': return 'transition'
    if f.endswith('high_pay_anim'):
        if n.startswith('light_fx') or n == 'bean_burst': return 'symbol-win-light'
        return 'symbols-high'
    if f.endswith('royals_anim'): return 'symbols-royals'
    if f.endswith('sym08_anim'): return 'symbol-cash-font' if n == 'cash_font' else 'symbol-cash-ball'
    if f.endswith('sym09_anim'): return 'symbol-jackpot-balls'
    if f.endswith('sym10_anim'): return 'symbol-wild'
    if f.endswith('sym13_to_19_anim'): return 'symbol-brain-jars'
    if f.endswith('sym_11_12_anim'):
        if re.match(r'(fgs_|f_e_s_|n_fgs_)', n) or n in ('expand_glow', 'tall'): return 'frankie-expanded-collect'
        return 'symbol-frankie-collect'
    if f.startswith('shell/'): return 'blueprint-shell'
    return 'unsorted-' + f.replace('/', '-')
def symgroup(k):
    if k <= 3: return 'symbols-royals'
    if k <= 7: return 'symbols-high'
    if k == 8: return 'symbol-cash-ball'
    if k == 9: return 'symbol-jackpot-balls'
    if k == 10: return 'symbol-wild'
    if k in (11, 12): return 'symbol-frankie-collect'
    return 'symbol-brain-jars'
# the atlas regions of the brain jars
atlas_regions = {}
for root, _, files in os.walk(os.path.join(run, 'raw')):
    for name in files:
        if name.endswith('.atlas'):
            for page in ex.parse_spine_atlas(open(os.path.join(root, name), encoding='utf-8').read()):
                atlas_regions[page['image'].rsplit('.', 1)[0]] = [r for r in page['regions'] if 'bounds' in r]
shutil.rmtree(os.path.join(run, 'components'), ignore_errors=True)
out, seen = [], collections.Counter()
opened = {}
def page_of(tid):
    if tid not in opened:
        opened[tid] = Image.open(os.path.join(run, tex[tid]['file'])); opened[tid].load()
    return opened[tid]
assert len(m['components']) == len(m['textures'])  # one component per picture file, in the same order
for c, t in zip(m['components'], m['textures']):
    assert c['texture'] == t['id']
    folder = folder_of(t); g = group(folder, c['name'])
    regions = atlas_regions.get(c['name'])
    pieces = []
    if regions:
        for r in regions:
            x, y, w, h = map(int, r['bounds']); rot = 'rotate' in r
            pieces.append((r['name'], x, y, w, h, rot))
    else:
        pieces.append((('frame_light_' + c['name']) if folder.endswith('frame_light') else c['name'], 0, 0, c['width'], c['height'], False))
    im = page_of(c['texture'])
    for name, x, y, w, h, rot in pieces:
        box = (x, y, x + (h if rot else w), y + (w if rot else h))
        piece = im.crop(box)
        if rot: piece = piece.transpose(Image.Transpose.ROTATE_270)
        sid = ex.slug(name); seen[(g, sid)] += 1
        if seen[(g, sid)] > 1: sid += f'-{seen[(g, sid)]}'
        target = f'components/{g}/{sid}.png'
        os.makedirs(os.path.dirname(os.path.join(run, target)), exist_ok=True)
        piece.save(os.path.join(run, target))
        out.append({'id': f'{g}/{sid}', 'name': name, 'atlas': c['atlas'], 'atlasName': g, 'page': c['name'], 'folder': folder, 'texture': c['texture'], 'rect': [x, y, w, h], 'box': list(box), 'rotated': rot, 'turn': 270 if rot else 0, 'width': piece.width, 'height': piece.height, 'file': target, 'usedBy': [], 'uses': 0})
m['components'] = out
ex.add_sequences(m)
NOT_SEQ = tuple(sys.argv[2:])
drop = {q['id'] for q in m['sequences'] if q['name'] in NOT_SEQ}
m['sequences'] = [q for q in m['sequences'] if q['id'] not in drop]
for c in m['components']:
    if c.get('sequence') in drop: c.pop('sequence')
def longest(o):
    t = 0
    if isinstance(o, dict):
        if isinstance(o.get('time'), (int, float)): t = o['time']
        for v in o.values(): t = max(t, longest(v))
    elif isinstance(o, list):
        for v in o: t = max(t, longest(v))
    return t
for s in m['spines']:
    sk = json.load(open(os.path.join(run, s['file'])))
    # no person's path is kept (providers.md): skeleton.audio / images emptied in the run's copy
    if sk.get('skeleton', {}).get('audio') or sk.get('skeleton', {}).get('images'):
        sk['skeleton']['audio'] = ''; sk['skeleton']['images'] = ''
        json.dump(sk, open(os.path.join(run, s['file']), 'w'), separators=(',', ':'))
    s['animations'] = [{'name': n, 'seconds': round(longest(a), 2)} for n, a in (sk.get('animations') or {}).items()]
    names = set()
    for skin in (sk.get('skins') or []):
        for slot, atts in (skin.get('attachments') or {}).items():
            for an, a in atts.items():
                names.add(a.get('path') or a.get('name') or an)
                seq = a.get('sequence')
                if seq: s.setdefault('sequenceAttachments', []).append({'name': a.get('path') or an, 'count': seq.get('count')})
    s['pictures'] = len(names)
    s['blendSlots'] = sorted({sl.get('blend') for sl in sk.get('slots', []) if sl.get('blend')})
m['counts'].update(components=len(m['components']), sequences=len(m['sequences']), framesInSequences=sum(len(s['frames']) for s in m['sequences']))
m['regrouped'] = 'atlasName is an art group set by the analyst from the folder and file name the client ships each loose picture under; `folder` is that folder, `page` the picture file (see the record). Running extract.py on raw/ again undoes it.'
json.dump(m, open(os.path.join(run, 'manifest.json'), 'w'), indent=1)
print(sorted(collections.Counter(c['atlasName'] for c in m['components']).items())); print(m['counts'])
print('sequences:', [(q['id'], len(q['frames'])) for q in m['sequences']])
