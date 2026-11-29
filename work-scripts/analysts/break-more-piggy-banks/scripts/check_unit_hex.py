# Reads <run>/art.json and <run>/analysis/*.json; for each unit reading, prints every cited hex value that is not in that
# unit's own measured palette, its components' palettes, its category's or the game's, and every "<hex> N%" whose N is
# not the share the unit's (or the game's) measured table shows, rounded as build_report.py's pct() rounds.
import json, re, sys, glob, os
run = sys.argv[1]
art = json.load(open(os.path.join(run, 'art.json')))
units = {u['id']: u for u in art['units']}
game = {p['hex']: p['share'] for p in art['game']['overall']['palette']}
pct = lambda v: round((v or 0) * 100)
bad = 0
for f in sorted(glob.glob(os.path.join(run, 'analysis/*.json'))):
    d = json.load(open(f))
    for key, rec in d.items():
        if os.path.basename(f) == 'game.json':
            own, comp = game, {}
        else:
            u = units[key]
            own = {p['hex']: p['share'] for p in u['measured'].get('palette', [])}
            comp = {}
            for c in u['components']:
                for p in art['components'].get(c, {}).get('palette') or []: comp.setdefault(p['hex'], []).append(p['share'])
            cat = {p['hex']: p['share'] for p in art['game']['byCategory'].get(u['category'], {}).get('palette', [])}
        for field, t in (rec.items() if isinstance(rec, dict) else [(key, rec)]):
            t = json.dumps(t)
            for m in re.finditer(r'#[0-9a-fA-F]{6}', t):
                h = m.group(0).lower()
                where = 'unit' if h in own else 'component' if h in comp else 'game' if h in game else None
                if where is None:
                    print('NOT IN UNIT', os.path.basename(f), key, field, h); bad += 1
                elif where != 'unit' and os.path.basename(f) != 'game.json':
                    print('from', where, key, field, h, comp.get(h) or game.get(h))
            for m in re.finditer(r'(#[0-9a-fA-F]{6})(?:\)| \([^)]*\))? (\d+)%', t):
                h, n = m.group(1).lower(), int(m.group(2))
                ok = (h in own and pct(own[h]) == n)
                if not ok:
                    print('SHARE', os.path.basename(f), key, field, h, n, 'unit', own.get(h), 'comp', comp.get(h) if os.path.basename(f) != 'game.json' else ''); bad += 1
print('problems:', bad)
