# scratch: measures the board games as work-scripts/backgrounds/measure_bg.py measures the leaders (its functions,
# copied unchanged). Reads Games-AI-art runs (game-screens/02-base, art.json); writes measured.json here only.
import json, os, sys, colorsys
import numpy as np
from PIL import Image
S = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, S)
from board_data import G, ART, box
R = '/home/user/Games-AI-art/runs/'
HUES=[(15,"red"),(45,"orange"),(70,"yellow"),(160,"green"),(200,"cyan"),(255,"blue"),(290,"purple"),(335,"magenta"),(360,"red")]
def hue_name(rgb):
    r,g,b=[v/255 for v in rgb]; h,l,s=colorsys.rgb_to_hls(r,g,b)
    if l<0.12: return 'black'
    if s<0.12: return 'white' if l>0.85 else 'grey'
    for lim,n in HUES:
        if h*360<=lim: return n
def pix(im,boxes):
    return np.concatenate([np.asarray(im.crop(b),dtype=np.float64).reshape(-1,3) for b in boxes])
def lin(c):
    c=c/255; return np.where(c<=0.04045,c/12.92,((c+0.055)/1.055)**2.4)
def stats(p):
    lum=(0.2126*p[:,0]+0.7152*p[:,1]+0.0722*p[:,2])/255
    mx=p.max(1)/255; mn=p.min(1)/255
    sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-9),0)
    o=np.sort(lum); p5=o[int(0.05*(len(o)-1))]; p95=o[int(0.95*(len(o)-1))]
    L=lin(p); rl=float((0.2126*L[:,0]+0.7152*L[:,1]+0.0722*L[:,2]).mean())
    m=p.mean(0)
    return {'pixels':int(len(p)),'brightness':round(float(lum.mean()),3),'contrast':round(float(p95-p5),3),'rmsContrast':round(float(lum.std()),3),
            'saturation':round(float(sat.mean()),3),'relativeLuminance':round(rl,4),'meanColour':'#%02x%02x%02x'%tuple(int(round(v)) for v in m),'meanHue':hue_name(m)}
def ratio(a,b):
    hi,lo=max(a,b),min(a,b); return round((hi+0.05)/(lo+0.05),2)
def cores(b,frac=0.5):
    x0,y0,x1,y1=b['grid'];cw=(x1-x0)/b['cols'];ch=(y1-y0)/b['rows'];o=[]
    for c in range(b['cols']):
        for r in range(b['rows']):
            cx=x0+cw*(c+.5);cy=y0+ch*(r+.5)
            o.append((round(cx-cw*frac/2),round(cy-ch*frac/2),round(cx+cw*frac/2),round(cy+ch*frac/2)))
    return o
def artfact(C,key):
    v=C[key]
    return {'component':key,'width':v['width'],'height':v['height'],'alpha':v.get('alpha'),'brightness':v.get('brightness'),'saturation':v.get('saturation'),'contrast':v.get('contrast')}
out={}
for g in G:
    b=box(g['run']); f=R+g['run']+'/game-screens/02-base.webp'; im=Image.open(f).convert('RGB')
    cs=cores(b)
    bg=stats(pix(im,b['bg'])); win=stats(pix(im,b['win'])); sym=stats(pix(im,cs)); field=stats(pix(im,[b['grid']]))
    C=json.load(open(R+g['run']+'/art.json'))['components']; a=ART[g['id']]
    out[g['id']]={'screenshot':{'file':'runs/'+g['run']+'/game-screens/02-base.webp','width':im.width,'height':im.height},
      'boxes':{'gameBackground':[list(x) for x in b['bg']],'reelGrid':list(b['grid']),'cols':b['cols'],'rows':b['rows'],'reelWindowPatches':[list(x) for x in b['win']],'symbolCores':[list(x) for x in cs]},
      'gameBackground':bg,'reelWindow':win,'symbols':sym,'reelFieldInPlay':field,
      'between':{'symbolsVsReelWindow':{'ratio':ratio(sym['relativeLuminance'],win['relativeLuminance']),'brightnessDifference':round(sym['brightness']-win['brightness'],3),'saturationDifference':round(sym['saturation']-win['saturation'],3)},
                 'reelWindowVsGameBackground':{'ratio':ratio(win['relativeLuminance'],bg['relativeLuminance']),'brightnessDifference':round(win['brightness']-bg['brightness'],3),'saturationDifference':round(win['saturation']-bg['saturation'],3),'darker':'reel window' if win['relativeLuminance']<bg['relativeLuminance'] else 'game background'},
                 'symbolsVsGameBackground':{'ratio':ratio(sym['relativeLuminance'],bg['relativeLuminance'])}},
      'artFiles':{'source':'runs/'+g['run']+'/art.json','baseBackground':[artfact(C,s) for s in a['base']],'featureBackground':{k:artfact(C,s) for k,s in a['feature'].items()},
                  'reelBacking':artfact(C,a['reel']) if a.get('reel') else None,'reelBackingFeature':{k:artfact(C,s) for k,s in a.get('reelFeature',{}).items()}}}
json.dump(out,open(S+'measured.json','w'),indent=1)
for k,v in out.items():
    a,w,s=v['gameBackground'],v['reelWindow'],v['symbols']
    print('%-26s | bg %.2f %.2f %.2f %-7s| win %.2f %.2f %.2f %-7s| sym %.2f %.2f | %5.2f %5.2f %s'%(k,a['brightness'],a['contrast'],a['saturation'],a['meanHue'],w['brightness'],w['contrast'],w['saturation'],w['meanHue'],s['brightness'],s['saturation'],v['between']['symbolsVsReelWindow']['ratio'],v['between']['reelWindowVsGameBackground']['ratio'],v['between']['reelWindowVsGameBackground']['darker']))
