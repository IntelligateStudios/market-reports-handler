# Checks a run's analysis/*.json against art.json: every unit outside provider-ui read with exactly the 13 fields;
# every hex a unit reading quotes is in that unit's measured palette (else says where it is found); every hex
# game.json quotes is in some measured palette; every "<hex> N%" equals the unit's (game.json: the game's) measured
# share rounded as build_report.py's pct() rounds; every "NxM" size quoted is a part size in the unit (unit files).
# python3 -I check_readings.py <run>
import json, re, sys, glob, os
run = sys.argv[1]
art = json.load(open(os.path.join(run, 'art.json')))
man = json.load(open(os.path.join(run, 'manifest.json')))
size = {c['id']: (c['width'], c['height']) for c in man['components']}
units = {u['id']: u for u in art['units']}
FIELDS = ['title', 'role', 'subject', 'style', 'rendering', 'colour', 'lighting', 'ambience', 'materials', 'variants', 'motion', 'construction', 'notes']
pct = lambda v: round((v or 0) * 100)
game = {p['hex']: p['share'] for p in art['game']['overall']['palette']}
anyp = dict(game)
for u in art['units']:
    for p in u.get('measured', {}).get('palette', []): anyp.setdefault(p['hex'], p['share'])
for c in art['game']['byCategory'].values():
    for p in c.get('palette', []): anyp.setdefault(p['hex'], p['share'])
bad = 0
read = {}
for f in sorted(glob.glob(os.path.join(run, 'analysis/*.json'))):
    name = os.path.basename(f)
    d = json.load(open(f))
    if name == 'game.json':
        t = json.dumps(d)
        for m in re.finditer(r'#[0-9a-fA-F]{6}', t):
            if m.group(0).lower() not in anyp: print('GAME hex not measured', m.group(0)); bad += 1
        for m in re.finditer(r'(#[0-9a-fA-F]{6}) (\d+)%', t):
            h, n = m.group(1).lower(), int(m.group(2))
            if h not in game or pct(game[h]) != n: print('GAME share', h, n, game.get(h)); bad += 1
        continue
    for key, rec in d.items():
        if key in read: print('read twice', key); bad += 1
        read[key] = name
        if key not in units: print('NO SUCH UNIT', name, key); bad += 1; continue
        if list(rec) != FIELDS: print('FIELDS', key, list(rec)); bad += 1
        u = units[key]
        own = {p['hex']: p['share'] for p in u['measured'].get('palette', [])}
        sizes = {size[c] for c in u['components']}
        for field, t in rec.items():
            for m in re.finditer(r'#[0-9a-fA-F]{6}', t):
                h = m.group(0).lower()
                if h not in own: print('HEX not in unit palette', key, field, h, 'elsewhere' if h in anyp else 'NOWHERE'); bad += 1
            for m in re.finditer(r'(#[0-9a-fA-F]{6})(?: \([^)]*\))? (\d+)%', t):
                h, n = m.group(1).lower(), int(m.group(2))
                if h not in own or pct(own[h]) != n: print('SHARE', key, field, h, n, own.get(h)); bad += 1
            for m in re.finditer(r'\b(\d{2,4})x(\d{2,4})\b', t):
                wh = (int(m.group(1)), int(m.group(2)))
                if wh not in sizes: print('SIZE not a part size', key, field, wh); 
for k, u in units.items():
    if u['category'] != 'provider-ui' and k not in read: print('UNREAD', k); bad += 1
print('units read', len(read), 'of', sum(1 for u in units.values() if u['category'] != 'provider-ui'), '| problems:', bad)
