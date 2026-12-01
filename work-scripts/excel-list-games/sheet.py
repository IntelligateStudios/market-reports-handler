# Contact sheets of screenshots, 2 columns x 3 rows, each labelled with its key: sheet.py <out prefix> <files...>
import sys
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:]
W, H = 760, 440
for n in range(0, len(files), 6):
    part = files[n:n + 6]
    sheet = Image.new('RGB', (W * 2, (H + 28) * 3), 'white')
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(part):
        im = Image.open(f).convert('RGB'); im.thumbnail((W, H))
        x, y = (i % 2) * W, (i // 2) * (H + 28)
        d.text((x + 6, y + 6), f.split('/')[-1], fill='black')
        sheet.paste(im, (x, y + 28))
    sheet.save(f'{out}-{n // 6 + 1}.jpg', quality=82)
    print(f'{out}-{n // 6 + 1}.jpg', [p.split('/')[-1] for p in part])
