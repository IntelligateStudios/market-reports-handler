# Reads the reading drafts beside this file (scene.py, symbols.py, interface.py, celebrations_effects.py, game.py) and writes
# <run>/analysis/{scene,symbols,interface,celebrations-effects,game}.json. Args: run folder.
import importlib.util, json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); run = sys.argv[1]
def load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join(here, n + '.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
FIELDS = ['title', 'role', 'subject', 'style', 'rendering', 'colour', 'lighting', 'ambience', 'materials', 'variants', 'motion', 'construction', 'notes']
os.makedirs(os.path.join(run, 'analysis'), exist_ok=True)
units = {u['id'] for u in json.load(open(os.path.join(run, 'art.json')))['units']}
seen = set()
for mod, out in [('scene', 'scene'), ('symbols', 'symbols'), ('interface', 'interface'), ('celebrations_effects', 'celebrations-effects')]:
    U = load(mod).U
    for k, v in U.items():
        assert list(v) == FIELDS, (k, list(v)); assert k in units, k; seen.add(k)
    json.dump(U, open(os.path.join(run, 'analysis', out + '.json'), 'w'), indent=1, ensure_ascii=False)
json.dump(load('game').G, open(os.path.join(run, 'analysis', 'game.json'), 'w'), indent=1, ensure_ascii=False)
print('written', len(seen), 'units; not read:', sorted(units - seen))
