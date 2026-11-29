# Reads <run>/manifest.json after regroup.py; takes numbered stills out of the frame sequences and writes it back.
import json, sys
p = sys.argv[1] + '/manifest.json'
m = json.load(open(p))
bad = lambda i: i in ('help-symbol-pictures/tile', 'logo/default', 'reel-board/slotBgFrame', 'spin-counter/spinCounterNum', 'statue-of-liberty/sceneCollectorProgress') or i.startswith('font-myriad-pro/')
m['sequences'] = [s for s in m['sequences'] if not bad(s['id'])]
for c in m['components']:
    if bad(c.get('sequence', '')): c.pop('sequence')
m['counts']['sequences'] = len(m['sequences']); m['counts']['framesInSequences'] = sum(len(s['frames']) for s in m['sequences'])
m['regrouped'] += ' Numbered stills that the sequence finder took for animations (the help pictures tile1 to tile19, the logo parts default1 to default3, slotBgFrame1 to 3, spinCounterNum1 to 3, the thirty gold pieces sceneCollectorProgress00 to 29, the font glyphs) were taken out of the sequences.'
json.dump(m, open(p, 'w'), indent=1); print(m['counts'])
# Also: the shell's bitmap font descriptors (fonts-v2/Anton*.json) list glyphs that live on other pages
# (`file: dynamic/<code>.webp`, loaded only when a game needs them). The generic reader cut those from the
# main page at 0,0, which is a wrong picture; they are taken out of the manifest and their cut files deleted.
import glob, os
run = sys.argv[1]
dyn = set()
for f in glob.glob(run + '/raw/*/apps/assets/main/assets/fonts-v2/*/*.json'):
    d = json.load(open(f)); img = d['meta']['image'].rsplit('.', 1)[0]
    for k, v in d['frames'].items():
        if 'file' in v: dyn.add((img, k[:-4]))
keep = []
for c in m['components']:
    if (c.get('page'), c['name']) in dyn:
        fp = os.path.join(run, c['file'])
        if os.path.exists(fp): os.remove(fp)
    else: keep.append(c)
print('font glyphs not on the page, removed:', len(m['components']) - len(keep))
m['components'] = keep; m['counts']['components'] = len(keep)
m['regrouped'] += ' Glyphs the shell font descriptors place on pages this game did not load were cut wrongly from the main page and are removed.'
json.dump(m, open(p, 'w'), indent=1)
