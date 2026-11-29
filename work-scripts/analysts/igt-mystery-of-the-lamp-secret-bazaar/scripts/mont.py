"""mont.py <folder> <out prefix> [cols]: contact sheets of the PNG frames in a folder, labelled by file name."""
import os, sys
from PIL import Image, ImageDraw
folder, out = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6
names = sorted(n for n in os.listdir(folder) if n.endswith(".png"))
tw, th = 240, 135
per = cols * 6
for page in range(0, len(names), per):
    chunk = names[page:page + per]
    sheet = Image.new("RGB", (cols * tw, ((len(chunk) + cols - 1) // cols) * (th + 14)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(chunk):
        im = Image.open(os.path.join(folder, n)).convert("RGB").resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 14)
        sheet.paste(im, (x, y + 14)); d.text((x + 2, y + 1), n, fill=(255, 255, 0))
    sheet.save(f"{out}-{page // per:02d}.jpg", quality=80)
    print(f"{out}-{page // per:02d}.jpg")
