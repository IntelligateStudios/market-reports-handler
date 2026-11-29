# Contact sheets of play frames: contact.py <frames dir> <out prefix> [per sheet]
import os, sys
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]
per = int(sys.argv[3]) if len(sys.argv) > 3 else 24
names = sorted(f for f in os.listdir(d) if f.endswith('.png'))
cols, tw, th = 4, 400, 225
for s in range(0, len(names), per):
    chunk = names[s:s + per]
    rows = (len(chunk) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * tw, rows * (th + 16)), 'white')
    g = ImageDraw.Draw(sheet)
    for i, n in enumerate(chunk):
        im = Image.open(os.path.join(d, n)).convert('RGB').resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 16)
        sheet.paste(im, (x, y + 16))
        g.text((x + 4, y + 2), n, fill='black')
    sheet.save(f'{out}-{s // per:02d}.jpg', quality=80)
    print(f'{out}-{s // per:02d}.jpg', len(chunk))
