# Makes contact sheets (JPEG) of the PNG frames in a folder: args folder, out prefix, [cols], [thumb width], [name filter]
import sys, glob, os
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 5; tw = int(sys.argv[4]) if len(sys.argv) > 4 else 384
flt = sys.argv[5] if len(sys.argv) > 5 else ''
fs = sorted(f for f in glob.glob(d + '/*.png') if flt in os.path.basename(f))
per = cols * 6
for i in range(0, len(fs), per):
    part = fs[i:i + per]; th = tw * 9 // 16 + 14
    sheet = Image.new('RGB', (cols * tw, ((len(part) + cols - 1) // cols) * th), 'black'); dr = ImageDraw.Draw(sheet)
    for j, f in enumerate(part):
        im = Image.open(f).convert('RGB').resize((tw, tw * 9 // 16)); x, y = (j % cols) * tw, (j // cols) * th
        sheet.paste(im, (x, y + 14)); dr.text((x + 2, y + 1), os.path.basename(f)[:-4], fill='white')
    sheet.save(f'{out}{i // per:02d}.jpg', quality=72)
print(len(fs))
