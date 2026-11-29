# Stacks the named sheets of <run>/sheets into one JPEG for viewing. Args: run, out file, sheet names.
import sys
from PIL import Image, ImageDraw
run, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]
ims = [Image.open('%s/sheets/%s.webp' % (run, n)).convert('RGB') for n in names]
o = Image.new('RGB', (1600, sum(i.height + 22 for i in ims)), (0, 0, 0)); y = 0; d = ImageDraw.Draw(o)
for n, i in zip(names, ims):
    d.text((6, y + 4), n, fill=(255, 255, 0)); o.paste(i, (0, y + 22)); y += i.height + 22
o.save(out, quality=85); print(o.size)
