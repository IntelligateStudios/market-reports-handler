# How RubyPlay skeletons name their pictures: gemspine.py <dir with .gem files>
import sys, os, collections, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpk

d = sys.argv[1]
images = collections.defaultdict(list)
spines = []
for f in sorted(os.listdir(d)):
    if not (f.startswith('G-') and f.endswith('.gem')):
        continue
    v, _, _ = mpk.load(os.path.join(d, f))
    for x in v.get('img', []):
        images[x['name']].append((f[:30], x['width'], x['height'], round(x['resolution'], 3)))
    for s in v.get('spine', []):
        spines.append((f[:30], s))
dups = {k: v for k, v in images.items() if len(v) > 1}
print('images', len(images), 'names in more than one pack', len(dups), list(dups.items())[:8])
used = set()
for f, s in spines:
    data = s['data']
    skins = data['skins']
    if isinstance(skins, dict):
        skins = [{'name': k, 'attachments': v} for k, v in skins.items()]
    paths = set()
    kinds = collections.Counter()
    for sk in skins:
        for slot, atts in sk.get('attachments', {}).items():
            for an, a in atts.items():
                kinds[a.get('type', 'region')] += 1
                if a.get('type', 'region') in ('region', 'mesh', 'linkedmesh'):
                    paths.add(a.get('path') or an)
    missing = sorted(p for p in paths if p not in images)
    used |= paths
    print(s['name'], 'skins', [k['name'] for k in skins], dict(kinds), 'pictures', len(paths), 'missing', len(missing), missing[:6])
    print('   skeleton', {k: v for k, v in data['skeleton'].items()})
print('used by skeletons', len(used & set(images)), 'of', len(images), 'pictures')
