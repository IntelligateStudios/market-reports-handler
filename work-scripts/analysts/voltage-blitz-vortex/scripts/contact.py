# Contact sheet of images: contact.py <out.png> <cell px> <cols> <file> [<file> ...]  (labels under each)
import sys, os
from PIL import Image, ImageDraw

out, cell, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
files = sys.argv[4:]
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGBA', (cols * cell, rows * (cell + 18)), (52, 52, 58, 255))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGBA')
    k = min(cell / im.width, cell / im.height)
    im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))))
    x, y = (i % cols) * cell, (i // cols) * (cell + 18)
    sheet.alpha_composite(im, (x + (cell - im.width) // 2, y + (cell - im.height) // 2))
    d.text((x + 3, y + cell + 3), os.path.basename(f)[:40], fill=(230, 230, 230, 255))
sheet.convert('RGB').save(out)
print(out, sheet.size)
