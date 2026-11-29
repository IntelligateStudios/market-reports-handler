# contact.py out.png cell files... : labelled grid on a mid-grey checker, 4 columns
import sys, os
from PIL import Image, ImageDraw
out, cell, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
cols = 4
rows = (len(files) + cols - 1) // cols
c = Image.new('RGB', (cols * cell, rows * (cell + 16)), (90, 90, 100))
d = ImageDraw.Draw(c)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGBA')
    im.thumbnail((cell - 4, cell - 4))
    x, y = (i % cols) * cell, (i // cols) * (cell + 16)
    c.paste(im, (x + 2, y + 2), im)
    d.text((x + 3, y + cell), os.path.basename(f)[:40], fill='white')
c.save(out)
