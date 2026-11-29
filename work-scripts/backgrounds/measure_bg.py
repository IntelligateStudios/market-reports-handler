# scratch: measures game background, reel window and symbol cores on each game's base-at-rest screenshot.
# Reads Games-AI-art runs (game-screens, art.json) and boxes.py; writes measured.json here. Writes nothing in the repositories.
import json,os,sys,colorsys
import numpy as np
from PIL import Image
S=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,S)
from boxes import B
from overlay import shot,cores
R='/home/user/Games-AI-art/runs/'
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
    lum=(0.2126*p[:,0]+0.7152*p[:,1]+0.0722*p[:,2])/255          # luma on encoded values, as tools/measure.py
    mx=p.max(1)/255; mn=p.min(1)/255
    sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-9),0)             # HSV saturation, as tools/measure.py
    o=np.sort(lum); p5=o[int(0.05*(len(o)-1))]; p95=o[int(0.95*(len(o)-1))]
    L=lin(p); rl=float((0.2126*L[:,0]+0.7152*L[:,1]+0.0722*L[:,2]).mean())   # WCAG relative luminance, mean
    m=p.mean(0)
    return {'pixels':int(len(p)),'brightness':round(float(lum.mean()),3),'contrast':round(float(p95-p5),3),'rmsContrast':round(float(lum.std()),3),
            'saturation':round(float(sat.mean()),3),'relativeLuminance':round(rl,4),'meanColour':'#%02x%02x%02x'%tuple(int(round(v)) for v in m),'meanHue':hue_name(m)}
def ratio(a,b):
    hi,lo=max(a,b),min(a,b); return round((hi+0.05)/(lo+0.05),2)
ART={
'ags-capital-gains':dict(base=['base_background_ls-2.25x/base_background_ls-2.25x'],feature={'free spins':'fs_background_ls-2.25x/fs_background_ls-2.25x'},reel='matrix_0-1x/MatrixBackground-reel_background'),
'igt-cash-eruption':dict(base=['bgd/bgd'],feature={'free spins':'bgd_fs/bgd_fs','bonus':'bgd_bg/bgd_bg'},reel='reel_background_spritesheet/reel_back_1',reelFeature={'free spins':'reel_background_spritesheet/reel_back_free_1'}),
'igt-cleopatra':dict(base=['backgroundBasegame/backgroundBasegame'],feature={'free spins':'backgroundFreespins/backgroundFreespins'},reel='frameII/reelsFrameBasegameBG',reelFeature={'free spins':'frameIII/reelsFrameFreespinsBG'}),
'igt-money-gong-emperor':dict(base=['Background--Main--Landscape-jpg'],feature={'features':'FeaturesBG-jpg'},reel='Reel--Main--Background-jpg',reelFeature={'bonus spins':'Reel--FS--Background-jpg'}),
'igt-mystery-of-the-lamp-secret-bazaar':dict(base=['default_webp80_jpg-0.84264b/baseGameBg'],feature={'bonus':'default_webp80_jpg-2.242151/bonusBg'}),
'igt-triple-cash-eruption':dict(base=['default_land_landscape_webp80_jpg-0/baseGameBg'],feature={'bonus':'default_land_landscape_webp80_jpg-1/bonusBg'}),
'inspired-bigger-piggy-bank-superwheel':dict(base=['backgroundStatic-0.75x/background'],feature={'free spins':'backgroundStatic2-0.75x/background_bonus'},reel='bonusTransition03-0.75x/ReelBacking',reelFeature={'super bonus':'bonusTransition03-0.75x/SuperBonus_ReelBacking'}),
'lnw-huff-n-even-more-puff-grand':dict(base=['background/bg_basegame'],feature={},reel='basegame/reel_frame'),
'lnw-huff-n-lots-of-goals':dict(base=['background/bg_basegame'],feature={'free games':'background/bg_freegame'},reel='basegame/reel_frame'),
'lnw-huff-n-puff-money-mansion':dict(base=['background/MM_day_bg','background/day_sky'],feature={'evening':'background/MM_evenig_bg','night':'background/MM_night_bg'},reel='basegame/darkpatch'),
'octoplay-777-hot-reels-megacharged':dict(base=['preload-90-100-4096-0/bgNormal'],feature={'free spins':'preload-90-100-4096-0/bgSpecial'},reel='main-90-100-4096-0/slotBg'),
'octoplay-fire-rail-express-hold-and-win':dict(base=['main-90-100-4096-1/bgNormal','main-90-100-4096-1/bgNormalCards'],feature={'hold and win':'main-90-100-4096-0/bgSpecial','jackpot hold and win':'main-90-100-4096-0/bgSpecial1'},reel='main-90-100-4096-0/slotBgNormal'),
'octoplay-mega-cash-boost-hold-and-win':dict(base=[],feature={}),
'octoplay-serpent-gold-hold-and-win':dict(base=['main-90-100-4096-1/bgNormal'],feature={'bonus':'main-90-100-4096-0/bgSpecial'},reel='main-90-100-4096-1/slotBgNormalLandscape'),
'octoplay-super-cash-boost-big-bad-bonus':dict(base=['main-90-100-4096-1/bgNormal'],feature={'bonus':'main-90-100-4096-0/bgSpecial'},reel='main-90-100-4096-0/slotBackground'),
'octoplay-the-lucky-fella-hold-and-win':dict(base=['main-90-100-4096-0/bgNormal'],feature={'free spins':'main-90-100-4096-0/bgSpecial'},reel='main-90-100-4096-0/slotBg'),
}
def artfact(C,suffix):
    ks=[k for k in C if k.endswith(suffix)]
    assert len(ks)==1,(suffix,ks)
    v=C[ks[0]]
    return {'component':ks[0],'width':v['width'],'height':v['height'],'alpha':v.get('alpha'),'brightness':v.get('brightness'),'saturation':v.get('saturation'),'contrast':v.get('contrast')}
out={}
for g in json.load(open(S+'games.json')):
    b=B[g['id']]; f=shot(g,b['screen']); im=Image.open(f).convert('RGB')
    cs=cores(b)
    bg=stats(pix(im,b['bg'])); win=stats(pix(im,b['win'])); sym=stats(pix(im,cs)); field=stats(pix(im,[b['grid']]))
    C=json.load(open(R+g['run']+'/art.json'))['components']; a=ART[g['id']]
    out[g['id']]={'screenshot':{'file':'runs/'+g['run']+'/game-screens/'+os.path.basename(f),'width':im.width,'height':im.height},
      'boxes':{'gameBackground':[list(x) for x in b['bg']],'reelGrid':list(b['grid']),'cols':b['cols'],'rows':b['rows'],'reelWindowPatches':[list(x) for x in b['win']],'symbolCores':[list(x) for x in cs]},
      'gameBackground':bg,'reelWindow':win,'symbols':sym,'reelFieldInPlay':field,
      'between':{'symbolsVsReelWindow':{'ratio':ratio(sym['relativeLuminance'],win['relativeLuminance']),'brightnessDifference':round(sym['brightness']-win['brightness'],3),'saturationDifference':round(sym['saturation']-win['saturation'],3)},
                 'reelWindowVsGameBackground':{'ratio':ratio(win['relativeLuminance'],bg['relativeLuminance']),'brightnessDifference':round(win['brightness']-bg['brightness'],3),'saturationDifference':round(win['saturation']-bg['saturation'],3),'darker':'reel window' if win['relativeLuminance']<bg['relativeLuminance'] else 'game background'},
                 'symbolsVsGameBackground':{'ratio':ratio(sym['relativeLuminance'],bg['relativeLuminance'])}},
      'artFiles':{'source':'runs/'+g['run']+'/art.json','baseBackground':[artfact(C,s) for s in a['base']],'featureBackground':{k:artfact(C,s) for k,s in a['feature'].items()},
                  'reelBacking':artfact(C,a['reel']) if a.get('reel') else None,'reelBackingFeature':{k:artfact(C,s) for k,s in a.get('reelFeature',{}).items()}}}
json.dump(out,open(S+'measured.json','w'),indent=1)
print('%-44s | bg  B    C    S   hue    | win B    C    S   hue    | sym B    S   | s:w   w:bg  darker'%'game')
for k,v in out.items():
    a,w,s=v['gameBackground'],v['reelWindow'],v['symbols']
    print('%-44s | %.2f %.2f %.2f %-7s| %.2f %.2f %.2f %-7s| %.2f %.2f | %5.2f %5.2f %s'%(k,a['brightness'],a['contrast'],a['saturation'],a['meanHue'],w['brightness'],w['contrast'],w['saturation'],w['meanHue'],s['brightness'],s['saturation'],v['between']['symbolsVsReelWindow']['ratio'],v['between']['reelWindowVsGameBackground']['ratio'],v['between']['reelWindowVsGameBackground']['darker']))
