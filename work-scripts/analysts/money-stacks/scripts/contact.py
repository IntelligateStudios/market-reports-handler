# contact sheet of frames: python3 -I contact.py <out.png> <files...>
import sys
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:]
W, H, N = 320, 180, 5
sheet = Image.new("RGB", (W * N, (H + 16) * ((len(files) + N - 1) // N)), (20, 20, 20))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB").resize((W, H))
    x, y = (i % N) * W, (i // N) * (H + 16)
    sheet.paste(im, (x, y + 16))
    d.text((x + 4, y + 2), f.split("/")[-1], fill=(255, 255, 0))
sheet.save(out)
