# Reads <run>/analysis/*.json, <run>/art.json and <run>/art-package.json; prints every hex value the readings cite that is
# not among the measured palettes, and every "<hex> N%" whose N differs from the share as the report's table rounds it.
import json, re, sys, glob, os
run = sys.argv[1]
art = json.load(open(os.path.join(run, 'art.json')))
pal = {}  # hex -> list of (where, share)
def add(where, p):
    for c in p or []:
        pal.setdefault(c['hex'].lower(), []).append((where, c['share']))
add('game', art['game']['overall'].get('palette'))
for k, v in art['game'].get('byCategory', {}).items(): add('cat:' + k, v.get('palette'))
for u in art['units']: add('unit:' + u['id'], u['measured'].get('palette'))
for k, v in art['components'].items(): add('comp:' + k, v.get('palette'))
pk = json.load(open(os.path.join(run, 'art-package.json')))
def walk(o, where):
    if isinstance(o, dict):
        if 'hex' in o and 'share' in o: pal.setdefault(o['hex'].lower(), []).append((where, o['share']))
        for k, v in o.items(): walk(v, where + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, where)
walk(pk, 'pkg')
pct = lambda v: round((v or 0) * 100)
bad = 0
for f in sorted(glob.glob(os.path.join(run, 'analysis/*.json'))):
    d = json.load(open(f))
    for key, rec in d.items():
        texts = rec.items() if isinstance(rec, dict) else [(key, rec)]
        for field, t in texts:
            t = json.dumps(t)
            for m in re.finditer(r'#[0-9a-fA-F]{6}', t):
                h = m.group(0).lower()
                if h not in pal:
                    print('NOT MEASURED', os.path.basename(f), key, field, h); bad += 1
            for m in re.finditer(r'(#[0-9a-fA-F]{6})[^#%]{0,40}?(\d+(?:\.\d+)?)%', t):
                h, n = m.group(1).lower(), float(m.group(2))
                shares = {pct(s) for w, s in pal.get(h, [])}
                if n not in shares:
                    print('SHARE', os.path.basename(f), key, field, h, n, 'measured', sorted(set((w, s) for w, s in pal.get(h, [])))[:6]); bad += 1
print('problems:', bad)
