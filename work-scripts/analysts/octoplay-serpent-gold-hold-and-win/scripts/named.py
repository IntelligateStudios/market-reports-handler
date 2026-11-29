# Reads <run>/manifest.json and components/; writes a labelled contact sheet (JPEG) of the components whose name matches the regex.
# Args: run, regex, out file, [thumb px]
import json, os, re, sys
from PIL import Image, ImageDraw
run, pat, out = sys.argv[1:4]; T = int(sys.argv[4]) if len(sys.argv) > 4 else 150
m = json.load(open(os.path.join(run, 'manifest.json')))
cs = [c for c in m['components'] if re.search(pat, c['name']) and re.match('main-90', c.get('page', c['atlasName']))]
seen = set(); pick = []
for c in cs:
    k = re.sub(r'_?\d+$', '', c['name']) if re.search(r'(Highlight|Effect|Flow|Pillar|Fire|coin|Hide|Particle)_?\d+$', c['name']) else c['name']
    if k in seen: continue
    seen.add(k); pick.append(c)
cols = 8; rows = (len(pick) + cols - 1) // cols
o = Image.new('RGB', (cols * T, rows * (T + 26)), (70, 70, 80)); d = ImageDraw.Draw(o)
for i, c in enumerate(pick):
    im = Image.open(os.path.join(run, c['file'])).convert('RGBA'); im.thumbnail((T - 6, T - 6))
    x, y = (i % cols) * T, (i // cols) * (T + 26); o.paste(im, (x + 3, y + 3), im)
    d.text((x + 2, y + T), c['name'][:24], fill=(255, 255, 0)); d.text((x + 2, y + T + 12), '%dx%d' % (c['width'], c['height']), fill=(200, 200, 200))
o.save(out, quality=82); print(len(pick), o.size)
