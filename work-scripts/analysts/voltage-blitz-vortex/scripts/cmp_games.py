# Compare the pictures and rigs of two RubyPlay captures (same resolution): cmp_games.py <raw A> <raw B> <out.json>
import sys, os, json, hashlib, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpk
from PIL import Image
import numpy as np


def load(raw):
    pics, rigs = {}, {}
    for root, _, files in os.walk(raw):
        for f in files:
            if f.startswith('G-') and f.endswith('.gem'):
                v, _, _ = mpk.load(os.path.join(root, f))
                for x in v['img']:
                    pics[x['name']] = x
                for s in v['spine']:
                    rigs[s['name']] = s['data']
    return pics, rigs


a, ra = load(sys.argv[1])
b, rb = load(sys.argv[2])
out = {'identicalBytes': [], 'samePixels': [], 'sameNameDifferent': [], 'onlyA': sorted(set(a) - set(b)), 'onlyB': sorted(set(b) - set(a)), 'rigs': {}}
for n in sorted(set(a) & set(b)):
    x, y = a[n], b[n]
    if hashlib.sha1(x['data']).digest() == hashlib.sha1(y['data']).digest():
        out['identicalBytes'].append(n)
        continue
    if (x['width'], x['height']) == (y['width'], y['height']):
        p = np.asarray(Image.open(io.BytesIO(x['data'])).convert('RGBA'), dtype=np.int16)
        q = np.asarray(Image.open(io.BytesIO(y['data'])).convert('RGBA'), dtype=np.int16)
        d = float(np.abs(p - q).mean())
        if d < 2.0:
            out['samePixels'].append(n)
            continue
    out['sameNameDifferent'].append(n)
for n in sorted(set(ra) | set(rb)):
    if n in ra and n in rb:
        ja, jb = json.dumps(ra[n], sort_keys=True), json.dumps(rb[n], sort_keys=True)
        out['rigs'][n] = 'identical' if ja == jb else 'same name, differs (bones %d/%d, animations %d/%d)' % (len(ra[n]['bones']), len(rb[n]['bones']), len(ra[n]['animations']), len(rb[n]['animations']))
    else:
        out['rigs'][n] = 'only A' if n in ra else 'only B'
json.dump(out, open(sys.argv[3], 'w'), indent=1)
print({k: len(v) for k, v in out.items() if isinstance(v, list)})
print(json.dumps(out['rigs'], indent=0))
