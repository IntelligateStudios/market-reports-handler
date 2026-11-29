# Compare the unpacked WebP pictures with the AVIF packs the client loaded; check trimming against attachments.
import sys, os, json, collections, io

run = sys.argv[1]
sys.path.insert(0, os.path.join(run, 'prep'))
import gem
from PIL import Image

prep = json.load(open(os.path.join(run, 'prep', 'prepared.json')))
pics = {p['name']: p for p in prep['pictures']}
raw = os.path.join(run, 'raw')
avif = {}
for root, _, files in os.walk(raw):
    for f in files:
        if f.startswith('G-') and f.endswith('.gem') and '_webp' not in root:
            v, _, _ = gem.load(os.path.join(root, f))
            for x in v['img']:
                avif[x['name']] = (x['width'], x['height'], round(x['resolution'], 4))
same = sum(1 for n, p in pics.items() if n in avif and avif[n] == (p['width'], p['height'], p['resolution']))
print('pictures', len(pics), 'in AVIF packs kept', len(avif), 'same name+size+resolution', same)
print('webp only (pack the capture lost):', len([n for n in pics if n not in avif]))
kinds = collections.Counter()
for p in list(pics.values())[:400]:
    b = open(os.path.join(raw, p['file']), 'rb').read(40)
    kinds[b[12:16]] += 1
print('webp chunk kinds (first 400):', kinds)
print('resolutions:', collections.Counter(p['resolution'] for p in pics.values()))
# trimming: attachment width/height (skeleton units, 3840 master) vs picture size / resolution
ratios = collections.Counter()
odd = []
for s in prep['skeletons']:
    d = json.load(open(os.path.join(raw, s['file'])))
    skins = d['skins'] if isinstance(d['skins'], list) else [{'name': k, 'attachments': v} for k, v in d['skins'].items()]
    for sk in skins:
        for slot, atts in sk['attachments'].items():
            for an, a in atts.items():
                t = a.get('type', 'region')
                if t != 'region':
                    continue
                p = pics.get(a.get('path') or an)
                if not p or 'width' not in a:
                    continue
                rw = a['width'] * p['resolution'] / max(p['width'], 1)
                rh = a['height'] * p['resolution'] / max(p['height'], 1)
                key = (round(rw, 2), round(rh, 2))
                ratios[key] += 1
                if abs(rw - 1) > 0.03 or abs(rh - 1) > 0.03:
                    odd.append((s['name'], an, a['width'], a['height'], p['width'], p['height'], p['resolution']))
print('attachment size x resolution / picture size:', ratios.most_common(8))
print('odd', len(odd), odd[:10])
