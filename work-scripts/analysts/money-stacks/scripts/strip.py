# strip of frames of one sequence: python3 -I strip.py <out.png> <step> <cell px> <files...>
import sys
from PIL import Image, ImageDraw
out, step, cell, files = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
files = files[::step]
N = min(10, len(files))
rows = (len(files) + N - 1) // N
sheet = Image.new("RGB", (cell * N, (cell + 14) * rows), (70, 72, 80))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGBA")
    im.thumbnail((cell, cell))
    x, y = (i % N) * cell, (i // N) * (cell + 14)
    sheet.paste(im, (x + (cell - im.width) // 2, y + 14 + (cell - im.height) // 2), im)
    d.text((x + 3, y + 1), f.split("/")[-1][-12:], fill=(255, 255, 0))
sheet.save(out)
