import sys, glob, os
from PIL import Image
pat, out = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(pat))
cols = 4
w, h = 640, 360
im = Image.new("RGB", (cols*w, ((len(fs)+cols-1)//cols)*h))
for i, f in enumerate(fs):
    t = Image.open(f).convert("RGB").resize((w, h))
    im.paste(t, ((i%cols)*w, (i//cols)*h))
im.save(out, quality=80)
print(len(fs), [os.path.basename(f) for f in fs])
