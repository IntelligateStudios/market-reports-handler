# Contact sheet of ten pictures, 5x2, labelled: grid.py <out> <files...>
import sys
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:]
W, H = 560, 313
sheet = Image.new('RGB', (W * 5, (H + 24) * 2), 'white')
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files[:10]):
    im = Image.open(f).convert('RGB').resize((W, H))
    x, y = (i % 5) * W, (i // 5) * (H + 24)
    d.text((x + 4, y + 4), f.split('/')[-1][:60], fill='black')
    sheet.paste(im, (x, y + 24))
sheet.save(out, quality=80)
