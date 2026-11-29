import sys, os
from PIL import Image, ImageDraw
files, out, cols, cell = sys.argv[1].split(','), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
rows = (len(files)+cols-1)//cols
sheet = Image.new('RGB', (cols*cell, rows*(cell+16)), (60,60,70))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGBA'); im.thumbnail((cell-4, cell-4))
    x, y = (i%cols)*cell, (i//cols)*(cell+16)
    bg = Image.new('RGBA', im.size, (60,60,70,255)); bg.alpha_composite(im)
    sheet.paste(bg.convert('RGB'), (x+2, y+2))
    d.text((x+2, y+cell), os.path.basename(f)[:30], fill=(255,255,0))
sheet.save(out)
