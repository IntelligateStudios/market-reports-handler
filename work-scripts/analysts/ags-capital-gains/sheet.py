import sys, os
from PIL import Image
d, pat, out = sys.argv[1], sys.argv[2], sys.argv[3]
fs = sorted(f for f in os.listdir(d) if pat in f)
cols = 4; w, h = 640, 360
im = Image.new('RGB', (cols*w, ((len(fs)+cols-1)//cols)*h))
for i, f in enumerate(fs):
    t = Image.open(os.path.join(d, f)).convert('RGB').resize((w, h))
    im.paste(t, ((i%cols)*w, (i//cols)*h))
im.save(out, quality=80)
print(fs)
