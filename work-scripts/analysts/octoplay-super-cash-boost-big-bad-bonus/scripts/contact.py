# Makes a contact sheet (JPEG) of the PNG frames given. Args: out file, columns, thumb width, frame files.
import sys, os
from PIL import Image, ImageDraw
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); files = sys.argv[4:]
th = tw * 9 // 16; rows = (len(files) + cols - 1) // cols
o = Image.new('RGB', (cols * tw, rows * (th + 14)), (0, 0, 0)); d = ImageDraw.Draw(o)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB').resize((tw, th)); x, y = (i % cols) * tw, (i // cols) * (th + 14)
    o.paste(im, (x, y + 14)); d.text((x + 3, y + 1), os.path.basename(f)[:-4], fill=(255, 255, 0))
o.save(out, quality=80); print(o.size)
