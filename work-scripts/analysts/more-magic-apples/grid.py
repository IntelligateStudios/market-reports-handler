# grid.py out.png w img... : contact sheet, 2 columns
import sys
from PIL import Image
out, w, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = [Image.open(f).convert('RGB') for f in files]
ims = [im.resize((w, int(im.height * w / im.width))) for im in ims]
h = max(im.height for im in ims)
c = Image.new('RGB', (w * 2, h * ((len(ims) + 1) // 2)), 'white')
for i, im in enumerate(ims):
    c.paste(im, ((i % 2) * w, (i // 2) * h))
c.save(out)
