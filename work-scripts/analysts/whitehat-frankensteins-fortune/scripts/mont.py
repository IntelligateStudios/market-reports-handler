import sys, glob, os
from PIL import Image, ImageDraw
src, out, pat = sys.argv[1], sys.argv[2], sys.argv[3]
files = sorted(glob.glob(os.path.join(src, pat)))
cols, w, h = 6, 320, 180
for k in range(0, len(files), 36):
    part = files[k:k+36]
    sheet = Image.new('RGB', (cols*w, ((len(part)+cols-1)//cols)*(h+14)), 'black'); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(part):
        try: im = Image.open(f).convert('RGB').resize((w, h))
        except Exception: continue
        sheet.paste(im, ((i%cols)*w, (i//cols)*(h+14)+14)); d.text(((i%cols)*w+3, (i//cols)*(h+14)+1), os.path.basename(f), fill='white')
    sheet.save(f'{out}-{k//36}.jpg', quality=80)
    print(f'{out}-{k//36}.jpg')
