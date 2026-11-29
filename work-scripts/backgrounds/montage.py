# scratch: tiles pictures 2x2 for viewing. args: out, then files
import sys
from PIL import Image
out=sys.argv[1];fs=sys.argv[2:]
W,H=780,440
n=len(fs);rows=(n+1)//2
m=Image.new('RGB',(W*2,H*rows),(30,30,30))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB');im.thumbnail((W,H));m.paste(im,((i%2)*W,(i//2)*H))
m.save(out)
