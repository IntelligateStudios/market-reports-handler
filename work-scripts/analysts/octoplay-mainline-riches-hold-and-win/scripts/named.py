# Reads <run>/manifest.json and components/; writes labelled contact sheets (JPEG) of the main-page sprites,
# one frame of each numbered sequence. Args: run, out prefix, [thumb px]
import json, os, re, sys
from PIL import Image, ImageDraw
run, out = sys.argv[1:3]; T = int(sys.argv[3]) if len(sys.argv) > 3 else 190
m = json.load(open(os.path.join(run, 'manifest.json')))
cs = [c for c in m['components'] if re.match('main-90', c.get('page', c['atlasName']))]
seen = set(); pick = []
for c in sorted(cs, key=lambda c: c['name'].lower()):
    k = re.sub(r'_?\d{2,}$', '', c['name'])
    if k in seen: continue
    seen.add(k); pick.append(c)
cols = 10; per = cols * 5
for s in range(0, len(pick), per):
    part = pick[s:s + per]; rows = (len(part) + cols - 1) // cols
    o = Image.new('RGB', (cols * T, rows * (T + 26)), (70, 70, 80)); d = ImageDraw.Draw(o)
    for i, c in enumerate(part):
        im = Image.open(os.path.join(run, c['file'])).convert('RGBA'); im.thumbnail((T - 6, T - 6))
        x, y = (i % cols) * T, (i // cols) * (T + 26); o.paste(im, (x + 3, y + 3), im)
        d.text((x + 2, y + T), c['name'][:30], fill=(255, 255, 0)); d.text((x + 2, y + T + 12), '%dx%d' % (c['width'], c['height']), fill=(220, 220, 220))
    o.save('%s%d.jpg' % (out, s // per), quality=80)
print(len(pick))
