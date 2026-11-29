# Contact sheet of a folder's PNG frames with their names. python3 -I sheet.py <folder> <out.png>
import sys, glob, os
from PIL import Image, ImageDraw
fs = sorted(glob.glob(os.path.join(sys.argv[1], '*.png')))
cols = 4
sheet = Image.new('RGB', (1280, ((len(fs) + cols - 1) // cols) * 180))
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').resize((320, 180))
    ImageDraw.Draw(im).text((4, 4), os.path.basename(f), fill='white')
    sheet.paste(im, ((i % cols) * 320, (i // cols) * 180))
sheet.save(sys.argv[2])
print(len(fs))
