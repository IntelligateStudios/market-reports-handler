# scratch: draws the chosen boxes on each screenshot (bg yellow, grid white, symbol cores cyan, window patches magenta) and a 2x zoom of the grid
import json,os,sys
from PIL import Image,ImageDraw
S=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,S)
from boxes import B
R='/home/user/Games-AI-art/runs/'
def shot(g,scr):
    d=R+g['run']+'/game-screens/'
    f=[x for x in sorted(os.listdir(d)) if x.startswith(scr) and not x.endswith('.json')][0]
    return d+f
def cores(b,frac=0.5):
    x0,y0,x1,y1=b['grid'];cw=(x1-x0)/b['cols'];ch=(y1-y0)/b['rows'];o=[]
    for c in range(b['cols']):
        for r in range(b['rows']):
            cx=x0+cw*(c+.5);cy=y0+ch*(r+.5)
            o.append((round(cx-cw*frac/2),round(cy-ch*frac/2),round(cx+cw*frac/2),round(cy+ch*frac/2)))
    return o
if __name__=='__main__':
    os.makedirs(S+'ov',exist_ok=True)
    for g in json.load(open(S+'games.json')):
        if len(sys.argv)>1 and g['id'] not in sys.argv[1:]: continue
        b=B[g['id']];im=Image.open(shot(g,b['screen'])).convert('RGB');dr=ImageDraw.Draw(im)
        for bx in b['bg']: dr.rectangle(bx,outline=(255,255,0),width=2)
        dr.rectangle(b['grid'],outline=(255,255,255),width=1)
        for bx in cores(b): dr.rectangle(bx,outline=(0,255,255),width=1)
        for bx in b['win']: dr.rectangle(bx,outline=(255,0,255),width=1)
        x0,y0,x1,y1=b['grid'];z=im.crop((x0-10,y0-10,x1+10,y1+10));s=min(2,1560/z.width);z=z.resize((int(z.width*s),int(z.height*s)),Image.LANCZOS)
        w=im.width; small=im.resize((int(w*780/w),int(im.height*780/w)))
        out=Image.new('RGB',(max(z.width,780),z.height+small.height),(40,40,40));out.paste(z,(0,0));out.paste(small,(0,z.height))
        out.save(S+'ov/'+g['id']+'.png')
