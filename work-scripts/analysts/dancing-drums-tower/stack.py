import sys
from PIL import Image
out, *files = sys.argv[1:]
ims=[Image.open(f).convert('RGB') for f in files]
W=max(i.width for i in ims); H=sum(i.height for i in ims)
s=Image.new('RGB',(W,H)); y=0
for i in ims: s.paste(i,(0,y)); y+=i.height
s.save(out, quality=85); print(s.size)
