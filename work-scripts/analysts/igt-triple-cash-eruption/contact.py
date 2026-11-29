import sys, os
from PIL import Image, ImageDraw
folder, out, pat = sys.argv[1], sys.argv[2], sys.argv[3]
names = sorted(n for n in os.listdir(folder) if n.endswith('.png') and n.startswith(tuple(pat.split(','))))
cols = 5; w, h = 384, 216
for k in range(0, len(names), 30):
    part = names[k:k+30]
    c = Image.new('RGB', (cols*w, ((len(part)+cols-1)//cols)*(h+14)))
    d = ImageDraw.Draw(c)
    for i, n in enumerate(part):
        try: im = Image.open(os.path.join(folder, n)).convert('RGB').resize((w, h))
        except Exception: continue
        c.paste(im, ((i%cols)*w, (i//cols)*(h+14)+14)); d.text(((i%cols)*w+2, (i//cols)*(h+14)), n, fill=(255,255,0))
    c.save(f'{out}-{k//30}.png'); print(f'{out}-{k//30}.png', len(part))
