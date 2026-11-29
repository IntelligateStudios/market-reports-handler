# Contact pages of a run's sheets, N to a page, with the unit id on each.
import sys, os
from PIL import Image, ImageDraw
run, out, per = sys.argv[1], sys.argv[2], int(sys.argv[3])
names = sys.argv[4:] or sorted(f[:-5] for f in os.listdir(run + '/sheets') if f.endswith('.webp'))
W = 1600; cols = 2; cw = W // cols
pages = [names[i:i + per] for i in range(0, len(names), per)]
for pi, pg in enumerate(pages):
    ims = []
    for n in pg:
        im = Image.open(f'{run}/sheets/{n}.webp').convert('RGB'); s = min(cw / im.width, 900 / im.height, 1)
        ims.append((n, im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))))))
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    H = sum(max(i.height for _, i in r) + 24 for r in rows)
    page = Image.new('RGB', (W, H), (60, 60, 60)); d = ImageDraw.Draw(page); y = 0
    for r in rows:
        x = 0
        for n, im in r:
            d.text((x + 4, y + 4), n, fill=(255, 255, 0)); page.paste(im, (x, y + 24)); x += cw
        y += max(i.height for _, i in r) + 24
    page.save(f'{out}/p{pi:02d}.png'); print(f'p{pi:02d}', pg)
