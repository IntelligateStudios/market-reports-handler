# Inventory of RubyPlay .gem graphics packs: geminv.py <dir with .gem files>
import sys, os, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpk

d = sys.argv[1]
tot = collections.Counter()
for f in sorted(os.listdir(d)):
    if not (f.startswith('G-') and f.endswith('.gem')):
        continue
    v, used, size = mpk.load(os.path.join(d, f))
    imgs = v.get('img', [])
    sp = v.get('spine', [])
    bf = v.get('bitmapFont', [])
    res = collections.Counter(round(x.get('resolution', 0), 3) for x in imgs)
    print('==', f[:70], 'img', len(imgs), 'spine', len(sp), 'fonts', len(bf), 'res', dict(res), 'other keys', [k for k in v if k not in ('img', 'spine', 'bitmapFont', 'audio')])
    for s in sp:
        sk = s['data'].get('skeleton', {})
        anims = list(s['data'].get('animations', {}))
        print('   spine', s['name'], sk.get('spine'), 'w', sk.get('width'), 'h', sk.get('height'), 'bones', len(s['data'].get('bones', [])), 'anims', len(anims), anims[:6])
    for b in bf:
        print('   font', {k: (v2 if not isinstance(v2, (bytes, list, dict)) else type(v2).__name__ + str(len(v2))) for k, v2 in b.items()})
    tot['img'] += len(imgs)
    tot['spine'] += len(sp)
    tot['font'] += len(bf)
    names = [x['name'] for x in imgs]
    print('   names', names[:40])
print(tot)
