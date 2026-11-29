"""Contact sheet of given images: mont.py out.png cols width files..."""
import sys
from PIL import Image, ImageDraw
out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
ims = []
for f in files:
    im = Image.open(f).convert("RGB"); im = im.resize((w, int(im.height * w / im.width))); ImageDraw.Draw(im).text((4, 4), f.split("/")[-1], fill=(255, 255, 0)); ims.append(im)
h = max(i.height for i in ims); rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * w, rows * h))
for n, im in enumerate(ims): sheet.paste(im, ((n % cols) * w, (n // cols) * h))
sheet.save(out)
