# scratch: draws a labelled 100px grid over a chosen screenshot per game
import json,sys,os
from PIL import Image,ImageDraw
S=os.path.dirname(os.path.abspath(__file__))+'/'
R='/home/user/Games-AI-art/runs/'
pick={'ags-capital-gains':'01-main','igt-cash-eruption':'01-main','igt-cleopatra':'01-main','igt-money-gong-emperor':'02-main','igt-mystery-of-the-lamp-secret-bazaar':'01-main','igt-triple-cash-eruption':'main-01-base-at-rest','inspired-bigger-piggy-bank-superwheel':'01-base-rest','lnw-huff-n-even-more-puff-grand':'01-base-at-res','lnw-huff-n-lots-of-goals':'01-base-at-res','lnw-huff-n-puff-money-mansion':'03-base-at-res','octoplay-777-hot-reels-megacharged':'02-main-01','octoplay-fire-rail-express-hold-and-win':'02-main','octoplay-mega-cash-boost-hold-and-win':'06-main','octoplay-serpent-gold-hold-and-win':'03-main-01','octoplay-super-cash-boost-big-bad-bonus':'03-main-01','octoplay-the-lucky-fella-hold-and-win':'03-main'}
if len(sys.argv)>2: pick={sys.argv[1]:sys.argv[2]}
for g in json.load(open(S+'games.json')):
    if g['id'] not in pick: continue
    d=R+g['run']+'/game-screens/'
    f=[x for x in os.listdir(d) if x.startswith(pick[g['id']]) and not x.endswith('.json')][0]
    im=Image.open(d+f).convert('RGB'); w,h=im.size
    dr=ImageDraw.Draw(im)
    for x in range(0,w,100):
        dr.line([(x,0),(x,h)],fill=(0,255,255) if x%500 else (255,0,255),width=1); dr.text((x+2,2),str(x),fill=(255,255,0))
    for y in range(0,h,100):
        dr.line([(0,y),(w,y)],fill=(0,255,255) if y%500 else (255,0,255),width=1); dr.text((2,y+2),str(y),fill=(255,255,0))
    os.makedirs(S+'grid',exist_ok=True)
    im.save(S+'grid/%s__%s.png'%(g['id'],pick[g['id']]))
    idx=json.load(open(d+'index.json'))
    cap=[e for e in (idx if isinstance(idx,list) else idx.get('screens',idx.get('items',[]))) if f in json.dumps(e)]
    print(g['id'],f,w,h,json.dumps(cap)[:300])
