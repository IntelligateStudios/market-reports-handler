import sys, os
from PIL import Image
run, out, maxh = sys.argv[1], sys.argv[2], 2600
names = sys.argv[3:]
pages, cur, h = [], [], 0
for n in names:
    im = Image.open(os.path.join(run, 'motion', n + '.webp')).convert('RGB')
    if im.height > maxh: im = im.resize((int(im.width * maxh / im.height), maxh))
    if h + im.height > maxh and cur: pages.append(cur); cur, h = [], 0
    cur.append(im); h += im.height + 6
if cur: pages.append(cur)
for i, p in enumerate(pages):
    page = Image.new('RGB', (1600, sum(x.height + 6 for x in p)), (255, 0, 255)); y = 0
    for x in p: page.paste(x, (0, y)); y += x.height + 6
    page.save(f'{out}-{i}.png'); print(f'{out}-{i}.png', page.size)
