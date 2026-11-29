import sys, glob, os
from PIL import Image, ImageDraw
src, out, pat = sys.argv[1], sys.argv[2], sys.argv[3]
files = sorted(glob.glob(os.path.join(src, pat)))
cols = 3; w, h = 640, 360
rows = (len(files) + cols - 1) // cols
m = Image.new('RGB', (cols * w, rows * (h + 14)), 'black'); d = ImageDraw.Draw(m)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB').resize((w, h))
    x, y = (i % cols) * w, (i // cols) * (h + 14)
    m.paste(im, (x, y + 14)); d.text((x + 3, y + 1), os.path.basename(f), fill='white')
m.save(out, quality=85)
print(len(files))
