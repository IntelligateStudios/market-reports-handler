import sys
from PIL import Image
out=sys.argv[1]; files=sys.argv[2:]
ims=[Image.open(f).convert('RGB') for f in files]
W=max(i.width for i in ims); H=sum(i.height for i in ims)
m=Image.new('RGB',(W,H),'white'); y=0
for i in ims: m.paste(i,(0,y)); y+=i.height
m.save(out, quality=88)
