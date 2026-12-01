# scratch: complexity (edge density on interface-free background patches), layout correlation and colour distance, ours against each leader.
import json, sys
import numpy as np
from PIL import Image
B={'comet':[(0,130,95,560),(1205,130,1280,560),(0,590,200,720),(1020,590,1280,720)],'moon':[(110,530,280,630),(1180,500,1280,650)],'airship':[(0,60,320,600),(980,280,1280,580)]}
def edges(im, boxes):
    im=im.convert('L').resize((1280,720),Image.LANCZOS)
    tot=n=0
    for b in boxes:
        a=np.asarray(im.crop(b),dtype=np.float64)/255
        g=np.hypot(np.abs(np.diff(a,axis=1))[:-1,:],np.abs(np.diff(a,axis=0))[:,:-1])
        tot+=(g>0.04).sum(); n+=g.size
    return round(float(tot/n),3)
def hist(im):
    a=np.asarray(im.convert('HSV').resize((320,180))).reshape(-1,3)
    h,_=np.histogramdd(a,bins=(12,4,4),range=((0,256),)*3); h=h.ravel(); return h/h.sum()
def dist(a,b): return round(float(1-np.sum(np.sqrt(hist(a)*hist(b)))),3)
def layout(a,b):
    x=np.asarray(a.convert('L').resize((64,36)),dtype=np.float64).ravel(); y=np.asarray(b.convert('L').resize((64,36)),dtype=np.float64).ravel()
    x-=x.mean(); y-=y.mean(); return round(float((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum())),2)
if __name__=='__main__':
    files=json.load(open(sys.argv[1]))
    for k,fs in files.items():
        L=Image.open(f'sources/leader/{k}.png').convert('RGB')
        print(k,'leader complexity',edges(L,B[k]))
        for name,f in fs.items():
            im=Image.open(f).convert('RGB')
            print('  ',name,'complexity',edges(im,B[k]),'distance',dist(im,L),'layout corr',layout(im,L))
