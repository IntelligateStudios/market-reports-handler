# Contact sheet of PNG/WebP files on a mid-grey ground, each fitted in a cell with its name.
# python3 -I contact.py <out.png> <cell w> <cell h> <cols> <files...>
import sys, os
from PIL import Image, ImageDraw
out, cw, ch, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
files = sys.argv[5:]
rows = (len(files) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cw, rows * (ch + 16)), (90, 90, 96))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGBA')
    k = min(cw / im.width, ch / im.height, 1.0 if im.width > cw or im.height > ch else min(cw / im.width, ch / im.height))
    im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))))
    x, y = (i % cols) * cw, (i // cols) * (ch + 16)
    sheet.paste(im, (x + (cw - im.width) // 2, y + 16 + (ch - im.height) // 2), im)
    d.text((x + 3, y + 2), os.path.basename(f), fill='white')
sheet.save(out)
print(sheet.size)
