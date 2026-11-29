import sys, glob, os
from PIL import Image, ImageDraw
run, out, *names = sys.argv[1:]
rows=[]
for n in names:
    for f in sorted(glob.glob(os.path.join(run,'motion',n+'--*.png'))):
        im=Image.open(f).convert('RGBA')
        k=min(1, 1500/im.width, 160/im.height)
        im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))))
        bg=Image.new('RGBA',(1500,im.height+16),(60,60,70,255))
        bg.alpha_composite(im,(0,16))
        ImageDraw.Draw(bg).text((2,2),os.path.basename(f),fill=(255,255,0,255))
        rows.append(bg)
H=sum(r.height for r in rows)
sheet=Image.new('RGB',(1500,H))
y=0
for r in rows: sheet.paste(r,(0,y)); y+=r.height
sheet.save(out,quality=80)
print(len(rows), sheet.size)
