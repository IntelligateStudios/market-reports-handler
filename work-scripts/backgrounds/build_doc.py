# scratch: joins ranks (reports/*/rankings.json), measured.json and read_data.py into
# documents/background-data.json and documents/background-recommendations.md. Writes those two files only.
import json,os,sys,glob,statistics
S=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,S)
from read_data import READ
H='/home/user/market-reports-handler/'
games=json.load(open(S+'games.json')); M=json.load(open(S+'measured.json'))
ED=[('Jul','july'),('Aug','august'),('Sep','september'),('Oct','october'),('Nov','november')]
EDN={'Jul':'July','Aug':'August','Sep':'September','Oct':'October','Nov':'November'}
reports={}
for f in glob.glob(H+'reports/*/rankings.json'):
    d=json.load(open(f)); rid=f.split('/')[-2]
    key=[k for k,n in ED if rid.endswith(n)][0]
    sl=[l for l in d['lists'] if l['id']=='slots'][0]
    reports[key]={'report':rid,'title':d['title'],'period':d['period'],'list':sl['title'],'metric':sl['metric'],'page':sl['page'],'ranksTaken':[sl['entries'][0]['rank'],sl['entries'][-1]['rank']],'notes':d.get('notes'),'entries':sl['entries']}
def norm(s): return ''.join(c for c in s.lower() if c.isalnum())
data=[]
for g in games:
    theo={}
    for k,_ in ED:
        r=reports[k]; hit=[e for e in r['entries'] if norm(e['game'])==norm(g['name'])]
        assert len(hit)<=1
        if hit:
            e=hit[0]
            if 'page' in e: pg,pn=e['page'],'as rankings.json gives it for the entry'
            elif e['rank']<=25 or k in('Jul','Aug'): pg,pn=r['page'],'the list\'s page in rankings.json'
            else: pg,pn=r['page']+1,'inference: rankings.json gives no page per entry; its notes place the list on pages %d and %d, the second holding ranks 26 to 50'%(r['page'],r['page']+1)
            theo[k]={'rank':e['rank'],'theoWinIndex':e['value'].replace('Theo Win Index ',''),'asStated':e['value'],'report':r['report'],'list':'slots','page':pg,'pageSource':pn}
        else:
            theo[k]=None
    last=[k for k,_ in ED if theo[k]][-1]
    rd=READ[g['id']]; m=M[g['id']]
    idx=json.load(open('/home/user/Games-AI-art/runs/'+g['run']+'/game-screens/index.json')); idx=idx if isinstance(idx,list) else idx.get('screens',idx.get('items'))
    nscreens=len(idx)
    data.append({'id':g['id'],'name':g['name'],'provider':g['provider'],'run':g['run'],'realScreensInRun':nscreens,
      'theo':{'sortEdition':last,'sortRank':theo[last]['rank'],'sortIndex':theo[last]['theoWinIndex'],'inNewestEdition':last=='Nov','editions':theo},
      'measured':m,
      'read':{'gameBackground':{'type':rd['bgType'],'label':rd['bgTypeLabel'],'description':rd['bg'],'elements':rd['elements'],'elementCount':len(rd['elements']),'layers':rd['layered'],'builtAs':rd['builtAs'],'motion':rd['motion'],'motionLabel':rd['movesLabel'],'motionSource':'the run\'s own reading (analysis/*.json); not checked by this section, which looked at stills'},
              'reelWindow':{'type':rd['winType'],'label':rd['winLabel'],'description':rd['win']},
              'featureMode':{'kinds':rd['featureKind'],'seen':rd['seen'],'description':rd['feature']},
              'caveat':rd.get('caveat'),'picturesOpened':['runs/'+g['run']+'/'+p for p in rd['opened']]}})
order={k:i for i,(k,_) in enumerate(ED)}
data.sort(key=lambda d:(-order[d['theo']['sortEdition']],d['theo']['sortRank']))
# ---- summary figures used in the text
def mv(d,reg,k): return d['measured'][reg][k]
def names(ds): return [d['id'] for d in ds]
bgB=[mv(d,'gameBackground','brightness') for d in data]; wB=[mv(d,'reelWindow','brightness') for d in data]
sw=[d['measured']['between']['symbolsVsReelWindow']['ratio'] for d in data]; wb=[d['measured']['between']['reelWindowVsGameBackground']['ratio'] for d in data]
win_darker=[d for d in data if d['measured']['between']['reelWindowVsGameBackground']['darker']=='reel window']
win_dark=[d for d in data if mv(d,'reelWindow','brightness')<=0.18]
win_quiet=[d for d in data if mv(d,'reelWindow','contrast')<=0.17]
win_quieter=[d for d in data if mv(d,'reelWindow','contrast')<mv(d,'gameBackground','contrast')]
sw4=[d for d in data if d['measured']['between']['symbolsVsReelWindow']['ratio']>=3.99]
sym_brighter=[d for d in data if mv(d,'symbols','brightness')>mv(d,'gameBackground','brightness')]
onehue=[d for d in data if mv(d,'gameBackground','saturation')>=0.88]
multi=[d for d in data if mv(d,'gameBackground','saturation')<0.88]
see=[d for d in data if d['read']['reelWindow']['type']=='see-through tint']
top=[d for d in data if d['theo']['inNewestEdition']]; rest=[d for d in data if not d['theo']['inNewestEdition']]
def rng(ds,f): v=[f(d) for d in ds]; return [min(v),max(v)]
recol=[d for d in data if set(d['read']['featureMode']['kinds'])&{'recolour','regrade'}]
newsc=[d for d in data if 'new scene' in d['read']['featureMode']['kinds']]
notseen=[d for d in data if 'not seen' in d['read']['featureMode']['kinds']]
cnt=lambda t:[d for d in data if d['read']['gameBackground']['type']==t]
summary={'games':len(data),'leaders':57,'leadersNotAnalysed':57-len(data),
 'backgroundTypes':{'scene':names(cnt('scene')),'field':names(cnt('field')),'lightOnly':names(cnt('light'))},
 'elementCountRange':rng(data,lambda d:d['read']['gameBackground']['elementCount']),
 'elementCountRangeScenes':rng(cnt('scene'),lambda d:d['read']['gameBackground']['elementCount']),
 'elementCountRangeFieldsAndLight':rng(cnt('field')+cnt('light'),lambda d:d['read']['gameBackground']['elementCount']),
 'reelWindowDarkerThanGameBackground':names(win_darker),'reelWindowBrightnessAtMost0.18':names(win_dark),'reelWindowContrastAtMost0.17':names(win_quiet),'reelWindowContrastBelowGameBackground':names(win_quieter),
 'reelWindowBrightnessRange':[min(wB),max(wB)],'gameBackgroundBrightnessRange':[min(bgB),max(bgB)],
 'symbolsVsReelWindowRange':[min(sw),max(sw)],'symbolsVsReelWindowMedian':round(statistics.median(sw),2),'symbolsVsReelWindowAtLeast3.99':names(sw4),
 'reelWindowVsGameBackgroundRange':[min(wb),max(wb)],
 'symbolsBrighterThanGameBackground':names(sym_brighter),'gameBackgroundBrightnessRangeWhereSymbolsBrighter':rng(sym_brighter,lambda d:mv(d,'gameBackground','brightness')),
 'symbolsBrightnessRange':rng(data,lambda d:mv(d,'symbols','brightness')),'symbolsSaturationRange':rng(data,lambda d:mv(d,'symbols','saturation')),
 'gameBackgroundSaturationAtLeast0.88':{'games':names(onehue),'saturationRange':rng(onehue,lambda d:mv(d,'gameBackground','saturation')),'brightnessRange':rng(onehue,lambda d:mv(d,'gameBackground','brightness'))},
 'gameBackgroundSaturationBelow0.88':{'games':names(multi),'saturationRange':rng(multi,lambda d:mv(d,'gameBackground','saturation')),'brightnessRange':rng(multi,lambda d:mv(d,'gameBackground','brightness'))},
 'gameBackgroundContrastRangeScenes':rng(cnt('scene'),lambda d:mv(d,'gameBackground','contrast')),'gameBackgroundContrastRangeFieldsAndLight':rng(cnt('field')+cnt('light'),lambda d:mv(d,'gameBackground','contrast')),
 'otherPaintedScenesSaturationRange':rng([d for d in cnt('scene') if d not in onehue],lambda d:mv(d,'gameBackground','saturation')),
 'providers':{p:len([d for d in data if d['provider']==p]) for p in sorted({d['provider'] for d in data})},
 'reelFieldInPlayBrightnessRange':rng(data,lambda d:mv(d,'reelFieldInPlay','brightness')),
 'seeThroughWindows':{'games':names(see),'brightnessRange':rng(see,lambda d:mv(d,'reelWindow','brightness'))},
 'featureMode':{'sameCompositionRecolouredOrRegraded':names(recol),'newScene':names(newsc),'noFeatureBackgroundSeenOrPlaced':names(notseen)},
 'rankedInNewestEdition':{'games':names(top),'gameBackgroundBrightnessRange':rng(top,lambda d:mv(d,'gameBackground','brightness')),'gameBackgroundSaturationRange':rng(top,lambda d:mv(d,'gameBackground','saturation')),'reelWindowBrightnessRange':rng(top,lambda d:mv(d,'reelWindow','brightness')),'symbolsVsReelWindowRange':rng(top,lambda d:d['measured']['between']['symbolsVsReelWindow']['ratio']),'elementCountRange':rng(top,lambda d:d['read']['gameBackground']['elementCount'])},
 'notRankedInNewestEdition':{'games':names(rest),'gameBackgroundBrightnessRange':rng(rest,lambda d:mv(d,'gameBackground','brightness')),'gameBackgroundSaturationRange':rng(rest,lambda d:mv(d,'gameBackground','saturation')),'reelWindowBrightnessRange':rng(rest,lambda d:mv(d,'reelWindow','brightness')),'symbolsVsReelWindowRange':rng(rest,lambda d:d['measured']['between']['symbolsVsReelWindow']['ratio']),'elementCountRange':rng(rest,lambda d:d['read']['gameBackground']['elementCount'])}}
out={'title':'Backgrounds of the leading US online slot games: the figures and readings behind documents/background-recommendations.md',
 'written':'2026-11-27',
 'request':{'who':'Roei','date':'2026-11-27','words':'send another agent to create recommendations section, focusing on "Game background , slot background , amount of elements of the background , contrast , saturation." To rank it, sorted by theo ranking where applicable.'},
 'sortRule':'Ours: each game stands at its rank in the most recent edition of the report that ranks it in "Top Game Ranks - Slots" (by Theo Win Index). Games ranked in a newer edition come before games last ranked in an older one; inside an edition, by that rank. Ranks and indices are copied as the reports state them, re-read from the five rankings.json files on 27 Nov 2026 after ranks 26 to 50 of the September, October and November editions were added. Every edition lists ranks 1 to 50 (reports.<edition>.ranksTaken); a game outside them is not ranked in that edition.',
 'reports':{k:{x:v[x] for x in('report','title','period','list','metric','page','ranksTaken','notes')} for k,v in reports.items()},
 'method':{'screenshot':'One real screenshot of the base game at rest per game, from the run\'s game-screens/ (named per game under measured.screenshot).',
  'regions':{'gameBackground':'Boxes chosen by eye on the background outside the reel board, clear of logo, prize plaques and buttons (measured.boxes.gameBackground).',
             'reelWindow':'Small boxes chosen by eye on bare reel window between symbols (measured.boxes.reelWindowPatches).',
             'symbols':'The centre half (50% of width and height) of every cell of the reel grid (measured.boxes.reelGrid, cols, rows, symbolCores). A core holds mostly symbol and some window where a symbol is thin.',
             'reelFieldInPlay':'The whole reel grid, symbols and window together.'},
  'boxes':'x0, y0, x1, y1 in pixels of the screenshot, origin top left.',
  'brightness':'Mean luma 0.2126 R + 0.7152 G + 0.0722 B on the stored (gamma-encoded) values, 0 to 1. Same formula as Games-AI-art tools/measure.py.',
  'contrast':'95th minus 5th percentile of that luma inside the region, 0 to 1. Same as tools/measure.py. rmsContrast is its standard deviation.',
  'saturation':'Mean HSV saturation (max - min) / max, 0 to 1. Same as tools/measure.py.',
  'between':'WCAG-style ratio (L1 + 0.05) / (L2 + 0.05) of the two regions\' mean relative luminance (sRGB linearised, then 0.2126 R + 0.7152 G + 0.0722 B), brighter over darker. brightnessDifference and saturationDifference are first region minus second.',
  'differsFromMeasurePy':'tools/measure.py measures a whole art file reduced to 160 px and weighted by alpha; here every pixel of a crop of a screenshot is counted, with no alpha. The artFiles figures are copied from each run\'s art.json and follow tools/measure.py.',
  'rounding':'The document\'s tables show brightness, contrast and saturation to two decimals; this file holds three.'},
 'recommendations':[
  {'n':1,'instruction':'Make the reel window the darkest, quietest part of the screen.','target':{'reelWindowBrightnessAtMost':0.18,'reelWindowContrastAtMost':0.17,'darkerThanGameBackground':True},'evidence':['summary.reelWindowBrightnessAtMost0.18','summary.reelWindowContrastAtMost0.17','summary.reelWindowDarkerThanGameBackground','summary.reelWindowContrastBelowGameBackground']},
  {'n':2,'instruction':'Separate the symbols from the window by about 4:1 in luminance, or by opposite hue.','target':{'symbolsVsReelWindowRatioAtLeast':4,'onAColouredWindowWithOppositeHue':2.7},'evidence':['summary.symbolsVsReelWindowRange','summary.symbolsVsReelWindowMedian','summary.symbolsVsReelWindowAtLeast3.99']},
  {'n':3,'instruction':'Keep the game background darker than the symbols; under a bright scene, darken the window hard.','target':{'gameBackgroundBrightness':[0.10,0.40],'underABrightSceneWindowToBackgroundRatioAtLeast':5},'evidence':['summary.symbolsBrighterThanGameBackground','summary.gameBackgroundBrightnessRangeWhereSymbolsBrighter','summary.symbolsBrightnessRange']},
  {'n':4,'instruction':'Five groups of elements at most, at the sides and the top.','target':{'elementGroupsAtMost':5},'evidence':['summary.elementCountRange','summary.backgroundTypes']},
  {'n':5,'instruction':'One hue can be saturated to the top if it stays dark; several hues cannot.','target':{'singleHue':{'saturationAtLeast':0.9,'brightnessAtMost':0.30},'severalHues':{'saturation':[0.45,0.75]}},'evidence':['summary.gameBackgroundSaturationAtLeast0.88','summary.gameBackgroundSaturationBelow0.88','summary.otherPaintedScenesSaturationRange']},
  {'n':6,'instruction':'For a feature mode, keep the composition and change the colour; paint a new scene only for the main bonus.','target':'pattern','evidence':['summary.featureMode','games[].measured.artFiles']},
  {'n':7,'instruction':'Use a see-through window only to show a feature object, and tint it dark.','target':{'tintedWindowBrightnessAtMost':0.15},'evidence':['summary.seeThroughWindows']}],
 'recommendationsNote':'Our inference from sixteen games; not findings about the market.',
 'summary':summary,'games':data}
os.makedirs(H+'documents',exist_ok=True)
json.dump(out,open(H+'documents/background-data.json','w'),indent=1,ensure_ascii=False)
json.dump({'summary':summary,'order':[(d['id'],d['theo']['sortEdition'],d['theo']['sortRank'],d['theo']['sortIndex']) for d in data]},open(S+'summary.json','w'),indent=1)
print(json.dumps(summary,indent=0)[:6000])
for d in data: print(d['theo']['sortEdition'],d['theo']['sortRank'],d['theo']['sortIndex'],d['id'])

# ---------------------------------------------------------------- the document
by={d['id']:d for d in data}
def L(i): return '[%s](#game-%s)'%(READ[i]['short'].replace(' Hold And Win','').replace(' Big Bad Bonus','').replace(' Secret Bazaar','').replace(' Megacharged','').replace(' Superwheel',''),i)
def LF(i): return '[%s](#game-%s)'%(by[i]['name'],i)
def f2(x): return '%.2f'%x
def rk(d): return '%s %d'%(d['theo']['sortEdition'],d['theo']['sortRank'])
def B(i,reg,k='brightness'): return f2(by[i]['measured'][reg][k])
def SW(i): return '%.2f'%by[i]['measured']['between']['symbolsVsReelWindow']['ratio']
def WB(i): return '%.2f'%by[i]['measured']['between']['reelWindowVsGameBackground']['ratio']
def join(xs):
    xs=list(xs); return xs[0] if len(xs)==1 else ', '.join(xs[:-1])+' and '+xs[-1]
def tab(head,rows):
    return '\n'.join(['| '+' | '.join(head)+' |','| '+' | '.join('---' for _ in head)+' |']+['| '+' | '.join(r)+' |' for r in rows])
s=summary; n=len(data)
CE,HE,TC,CL,FR,CG='igt-cash-eruption','lnw-huff-n-even-more-puff-grand','igt-triple-cash-eruption','igt-cleopatra','octoplay-fire-rail-express-hold-and-win','ags-capital-gains'
H7,MG,MM,GO,LA,MC='octoplay-777-hot-reels-megacharged','igt-money-gong-emperor','lnw-huff-n-puff-money-mansion','lnw-huff-n-lots-of-goals','igt-mystery-of-the-lamp-secret-bazaar','octoplay-mega-cash-boost-hold-and-win'
PB,LF_,SG,SC='inspired-bigger-piggy-bank-superwheel','octoplay-the-lucky-fella-hold-and-win','octoplay-serpent-gold-hold-and-win','octoplay-super-cash-boost-big-bad-bonus'
allids=[d['id'] for d in data]
dark=s['reelWindowBrightnessAtMost0.18']; quiet=s['reelWindowContrastAtMost0.17']; darker=s['reelWindowDarkerThanGameBackground']; quieter=s['reelWindowContrastBelowGameBackground']
assert set(allids)-set(dark)=={CE,TC,CL} and set(allids)-set(darker)=={CL,H7} and set(allids)-set(quieter)=={CL,H7} and set(allids)-set(quiet)=={CE,CL,MM,H7}
sw4=s['symbolsVsReelWindowAtLeast3.99']; symb=s['symbolsBrighterThanGameBackground']; assert set(allids)-set(symb)=={GO,MM}
one=s['gameBackgroundSaturationAtLeast0.88']; assert set(one['games'])=={CE,CL,CG,MG,MC,LF_}
wd=sorted([i for i in darker],key=lambda i:-by[i]['measured']['between']['reelWindowVsGameBackground']['ratio']); assert wd[:2]==[GO,MM]
fm=s['featureMode']; recol=fm['sameCompositionRecolouredOrRegraded']; newsc=fm['newScene']
top=s['rankedInNewestEdition']; rest=s['notRankedInNewestEdition']
see=s['seeThroughWindows']
af=lambda i:by[i]['measured']['artFiles']
def fb(i,k,key='brightness'): return f2(af(i)['featureBackground'][k][key])
def bb(i,j=0,key='brightness'): return f2(af(i)['baseBackground'][j][key])
prov=s['providers']
doc=[]
A=doc.append
A('Written 27 Nov 2026 for Roei, who asked: "send another agent to create recommendations section, focusing on "Game background , slot background , amount of elements of the background , contrast , saturation." To rank it, sorted by theo ranking where applicable." (Roei, 27 Nov 2026)')
A('')
A(f'This section covers five things for every game: the **game background** (the scene or field behind and around the reels), the **slot background** (the reel window: what sits behind the symbols), **how many elements** the background holds, **contrast** and **saturation**.')
A('')
A(f'**What it rests on.** The {n} of {s["leaders"]} leading slot games whose art analysis is finished: IGT {prov["IGT"]}, Octoplay {prov["Octoplay"]}, Light & Wonder {prov["Light & Wonder"]}, AGS {prov["AGS"]} and Inspired {prov["Inspired"]}. Games Global, Aristocrat and White Hat Studios are absent because their demos could not be opened. So this says what the leaders we could open do, not what the market does.')
A('')
A('**The sort rule (ours).** Every table and list of games is in this order: each game stands at its rank in the most recent edition of the Eilers-Fantini report that ranks it in "Top Game Ranks – Slots" (by Theo Win Index). Games ranked in a newer edition come first; inside an edition, by that rank. The rank and the index are copied as the report states them. Each edition lists ranks 1 to 50; a game outside them is not ranked in that edition. Six games are ranked in the November 2026 edition; the other ten are not, and stand at their last ranked edition (October, September, August or July).')
A('')
A('**Measured and read.** *Measured* figures come from pixels: one real screenshot of each base game at rest, cropped into game background, reel window and symbols (the Method part gives the formulas; the crop boxes are in `documents/background-data.json`). *Read* statements are written from the pictures by looking at them, and mark inference as inference. Report figures are as stated.')
A('')
A('## Recommendations')
A('')
A(f'These are our inference from {n} games, not findings about the market. Each names the games and the figures it rests on.')
A('')
A('1. **Reel window:** make it the darkest, quietest part of the screen: brightness 0.18 or less, contrast 0.17 or less.')
A('2. **Symbols against the window:** about 4:1 in luminance on a dark window, or a cool window under warm symbols.')
A('3. **Game background:** keep it darker than the symbols (0.10 to 0.40); under a bright scene, darken the window hard.')
A('4. **Elements:** five groups at most, at the sides and the top; nothing that matters behind the reels.')
A('5. **Saturation:** one hue can go to 0.9 and above if it stays dark; a painted scene of several hues stays at 0.45 to 0.75.')
A('6. **Feature mode:** keep the composition and change the colour; paint a new scene only for the main bonus.')
A('7. **See-through window:** only to show a feature object behind the reels, and tinted to 0.15 or darker.')
A('')
A('### 1. Make the reel window the darkest, quietest part of the screen')
A('')
A('- **Do:** put a plain dark panel behind the symbols. No picture in it; a faint pattern at most.')
A('- **Target:** window brightness 0.18 or less, contrast inside the window 0.17 or less, and darker than the game background around it.')
A(f'- **Measured:** {len(dark)} of {n} windows have a brightness of 0.18 or less ({f2(min(by[i]["measured"]["reelWindow"]["brightness"] for i in dark))} to {f2(max(by[i]["measured"]["reelWindow"]["brightness"] for i in dark))}). The three others are the teal cells of {L(CE)} ({B(CE,"reelWindow")}) and {L(TC)} ({B(TC,"reelWindow")}) and the cream window of {L(CL)} ({B(CL,"reelWindow")}). {len(quiet)} of {n} have a contrast of 0.17 or less. In {len(darker)} of {n} the window is darker than the game background, and in {len(quieter)} of {n} it has less contrast than the game background; the exceptions to both are {L(CL)} and {L(H7)} (a window of {B(H7,"reelWindow")} on a backdrop of {B(H7,"gameBackground")}).')
A(f'- **Read:** where the window has a pattern it is faint and in the window\'s own colour: a fret ({L(CE)}, {L(TC)}), a weave ({L(FR)}), a chevron ({L(MC)}), damask ({L(LA)}), a carved relief ({L(SG)}), a snout emblem ({L(SC)}), wood grain ({L(LF_)}).')
A('')
A('### 2. Separate the symbols from the window by about 4:1, or by opposite hue')
A('')
A('- **Do:** check every symbol against the bare window. On a near-black window, rely on brightness. On a coloured window, rely on hue: a cool window under warm symbols.')
A('- **Target:** a symbols-to-window luminance ratio of about 4:1 or more on a dark window. On a coloured window 2.7:1 can work if the hues are opposite.')
A(f'- **Measured:** the ratio runs from {f2(s["symbolsVsReelWindowRange"][0])} to {f2(s["symbolsVsReelWindowRange"][1])}, median {f2(s["symbolsVsReelWindowMedian"])}; {len(sw4)} of {n} games measure 3.99 or more. The game ranked first, {L(CE)}, measures only {SW(CE)}, and {L(TC)} {SW(TC)}: both put red, orange and gold symbols (read) on a teal window (mean colour measured `{by[CE]["measured"]["reelWindow"]["meanColour"]}` and `{by[TC]["measured"]["reelWindow"]["meanColour"]}`). The lowest are {L(CL)} ({SW(CL)}), {L(LF_)} ({SW(LF_)}) and {L(H7)} ({SW(H7)}).')
A(f'- **Read:** a symbol that must stand out brings its own tile: black behind the fireballs ({L(CE)}, {L(TC)}), a coloured cloth behind each picture symbol ({L(CL)}), a coloured square behind the high symbols ({L(CG)}).')
A('')
A('### 3. Keep the game background darker than the symbols')
A('')
A('- **Do:** let the symbols be the brightest large thing on the screen. If the theme needs a bright scene, put a heavy dark tint between it and the symbols.')
A(f'- **Target:** game background brightness 0.10 to 0.40, against symbols at {f2(s["symbolsBrightnessRange"][0])} to {f2(s["symbolsBrightnessRange"][1])}. Under a brighter scene, a window at least 5:1 darker than the background.')
A(f'- **Measured:** the symbols are brighter than the game background in {len(symb)} of {n} games; in those the background measures {f2(s["gameBackgroundBrightnessRangeWhereSymbolsBrighter"][0])} to {f2(s["gameBackgroundBrightnessRangeWhereSymbolsBrighter"][1])}. The two bright scenes are {L(GO)} ({B(GO,"gameBackground")}) and {L(MM)} ({B(MM,"gameBackground")}); both tint the window down to {B(GO,"reelWindow")} and {B(MM,"reelWindow")}, which gives the two largest window-to-background ratios among the games with a darker window ({WB(GO)} and {WB(MM)}).')
A(f'- **Measured, contrast inside the background:** the nine painted scenes run from {f2(s["gameBackgroundContrastRangeScenes"][0])} to {f2(s["gameBackgroundContrastRangeScenes"][1])}; the seven fields and light-only backdrops from {f2(s["gameBackgroundContrastRangeFieldsAndLight"][0])} to {f2(s["gameBackgroundContrastRangeFieldsAndLight"][1])}. Both kinds are among the six games of the November edition, so we set no target for it.')
A('')
A('### 4. Five groups of elements at most, at the sides and the top')
A('')
A('- **Do:** plan the background as a frame around the reels. Count its groups of elements; stop at five. Put nothing that matters in the middle.')
A(f'- **Read:** counted on the base-game screenshots, the backgrounds hold {s["elementCountRange"][0]} to {s["elementCountRange"][1]} groups of elements: {s["elementCountRangeScenes"][0]} to {s["elementCountRangeScenes"][1]} in the nine painted scenes, {s["elementCountRangeFieldsAndLight"][0]} to {s["elementCountRangeFieldsAndLight"][1]} in the seven fields and light-only backdrops. Nine games paint a place; five use a flat, graded or patterned field ({join(L(i) for i in s["backgroundTypes"]["field"])}); two use light alone ({join(L(i) for i in s["backgroundTypes"]["lightOnly"])}).')
A(f'- **Read:** the reels and the prize plaques cover the middle of the picture. The mansion at the end of the avenue is hidden behind the wheel ({L(HE)}); the building site painted into the meadow is hidden behind the reels ({L(SC)}); the reels cover the middle of the mansion front ({L(MM)}).')
A('- **Read, from the runs\' own readings of frames and files:** in the fourteen games with a background picture, the picture itself stays still; what moves sits over it (torch flames, sparks, light shafts, swaying leaves). The two light-only backdrops move all the time. This section looked at stills, so it did not check motion itself.')
A('')
A('### 5. One hue can be saturated to the top; several hues cannot')
A('')
A('- **Do:** choose one of two patterns. A single-hue field or scene, saturated and dark. Or a painted scene of several hues, moderately saturated.')
A('- **Target:** single hue: saturation 0.9 and above with brightness 0.30 or less. Several hues: saturation 0.45 to 0.75.')
A(f'- **Measured:** six game backgrounds measure a saturation of 0.88 or more ({f2(one["saturationRange"][0])} to {f2(one["saturationRange"][1])}), and all six are dark ({f2(one["brightnessRange"][0])} to {f2(one["brightnessRange"][1])}): {join("%s %s"%(L(i),B(i,"gameBackground","saturation")) for i in one["games"])}. The other ten measure {f2(s["gameBackgroundSaturationBelow0.88"]["saturationRange"][0])} to {f2(s["gameBackgroundSaturationBelow0.88"]["saturationRange"][1])}; the eight painted scenes among them {f2(s["otherPaintedScenesSaturationRange"][0])} to {f2(s["otherPaintedScenesSaturationRange"][1])}.')
A('- **Read:** each of the six is one family of hue: orange-red stone, a violet to magenta sky, banknote green, red, red, clover green. The moderate ones mix hues: blue sky with green trees, red brick with blue sky, green pitch with a pink crowd.')
A(f'- **Measured:** the symbols\' saturation runs from {f2(s["symbolsSaturationRange"][0])} to {f2(s["symbolsSaturationRange"][1])}. A window\'s saturation figure means little when the window is near black, so we set no target for it.')
A('')
A('### 6. For a feature mode, keep the composition and change the colour')
A('')
A('- **Do:** make the free spins or Hold and Win background from the base background: recolour it or regrade it to another time of day. Keep a new painting for the one bonus that carries the game.')
A(f'- **Read:** {len(recol)} of {n} games keep the composition and change its colour or light: {join(L(i) for i in recol)}. Five paint a new scene for a bonus: {join(L(i) for i in newsc)} ({L(CE)} does both: a regrade for free spins, a new scene for the bonus). For {join(L(i) for i in fm["noFeatureBackgroundSeenOrPlaced"])} no feature background was seen or could be placed. Of the ten recolours, six were seen in play and four are read from the files; the notes below say which.')
A(f'- **Read:** seven of the ten recolours turn towards red, orange or gold ({join(L(i) for i in [CE,CL,CG,H7,MC,SG,SC])}); three turn to night or purple ({join(L(i) for i in [MM,GO,LF_])}; the mansion also has a red and yellow evening).')
A(f'- **Measured, on the background art files (figures from each run\'s `art.json`):** the brightness does not move one way. Base to feature: {L(H7)} {bb(H7)} to {fb(H7,"free spins")}, {L(CE)} {bb(CE)} to {fb(CE,"free spins")} (free spins), {L(CG)} {bb(CG)} to {fb(CG,"free spins")}, {L(CL)} {bb(CL)} to {fb(CL,"free spins")}, {L(GO)} {bb(GO)} to {fb(GO,"free games")}. So the signal of a feature is the hue, not more light.')
A(f'- **Read:** the window follows the background. Cream turns tan ({L(CL)}, seen), the wooden board turns purple ({L(LF_)}, seen), the red neon frame turns gold ({L(MC)}, seen), the dark red backing turns gold ({L(MG)}, from the file).')
A('')
A('### 7. Use a see-through window only to show a feature object, and tint it dark')
A('')
A('- **Do:** keep the window opaque unless something behind the reels is part of the game. If it is, lay a dark tint over it.')
A(f'- **Target:** a tint that brings the window to a brightness of 0.15 or less.')
A(f'- **Read:** {len(see["games"])} of {n} games have a see-through window, and each shows a feature object through it: a prize wheel ({L(HE)}, {L(GO)}, {L(PB)}) or the prize plates on a mansion ({L(MM)}). The other twelve windows are opaque.')
A(f'- **Measured:** the four tinted windows measure {f2(see["brightnessRange"][0])} to {f2(see["brightnessRange"][1])}. The cost shows in {L(MM)}: its window contrast is {B(MM,"reelWindow","contrast")}, the highest of the thirteen dark windows, because the plates behind stay readable.')
A('')
A('### What the rank order shows, and what it does not')
A('')
A(f'The six games of the November edition and the ten ranked only in earlier editions overlap on every measure. Game background brightness: {f2(top["gameBackgroundBrightnessRange"][0])} to {f2(top["gameBackgroundBrightnessRange"][1])} against {f2(rest["gameBackgroundBrightnessRange"][0])} to {f2(rest["gameBackgroundBrightnessRange"][1])}. Game background saturation: {f2(top["gameBackgroundSaturationRange"][0])} to {f2(top["gameBackgroundSaturationRange"][1])} against {f2(rest["gameBackgroundSaturationRange"][0])} to {f2(rest["gameBackgroundSaturationRange"][1])}. Symbols to window: {f2(top["symbolsVsReelWindowRange"][0])} to {f2(top["symbolsVsReelWindowRange"][1])} against {f2(rest["symbolsVsReelWindowRange"][0])} to {f2(rest["symbolsVsReelWindowRange"][1])}. Elements: {top["elementCountRange"][0]} to {top["elementCountRange"][1]} against {rest["elementCountRange"][0]} to {rest["elementCountRange"][1]}.')
A('')
A(f'The two highest-ranked games here do opposite things: {L(CE)} has an opaque teal window in an orange-red hall, {L(HE)} a see-through tint over a wheel in a blue and green garden. One difference is in the figures: the only three windows brighter than 0.18 ({L(CE)}, {L(TC)}, {L(CL)}) are all in the November edition, and all three are IGT games. That is a provider\'s habit as much as a ranking effect. Sixteen games are too few to claim a trend, and a rank reflects the game\'s maths, features, brand, age and distribution as well as its art.')
A('')
A('## The tables')
A('')
A('All in the sort order stated above. "Rank" is the edition and the rank the game is sorted on.')
A('')
A('### Theo rank')
A('')
A(tab(['Game','Provider','Sorted on','Rank','Theo Win Index'],[[LF(d['id']),d['provider'],EDN[d['theo']['sortEdition']]+' 2026 edition',str(d['theo']['sortRank']),d['theo']['sortIndex']] for d in data]))
A('')
A('Rank and Theo Win Index in each edition, as the reports state them (list "Top Game Ranks – Slots"; pages are in the data file). A dash means the game is not among the 50 ranks of that edition.')
A('')
A(tab(['Game','Jul','Aug','Sep','Oct','Nov'],[[L(d['id'])]+[('%d · %s'%(d['theo']['editions'][k]['rank'],d['theo']['editions'][k]['theoWinIndex']) if d['theo']['editions'][k] else '–') for k,_ in ED] for d in data]))
A('')
A('### What the backgrounds are (read)')
A('')
A(tab(['Game','Rank','Game background','Elements','Reel window'],[[L(d['id']),rk(d),d['read']['gameBackground']['label'],str(d['read']['gameBackground']['elementCount']),d['read']['reelWindow']['label']] for d in data]))
A('')
A('How each is built and what moves. The motion column repeats each run\'s own reading of its frames and files; this section looked at stills.')
A('')
A(tab(['Game','Rank','Built as','Motion'],[[L(d['id']),rk(d),d['read']['gameBackground']['builtAs'],d['read']['gameBackground']['motionLabel']] for d in data]))
A('')
A('### Game background (measured)')
A('')
A('Measured on the background around the reels in the base-game screenshot. The last column is the base background art file\'s own brightness, contrast and saturation from the run\'s `art.json`.')
A('')
def artcell(d):
    b=d['measured']['artFiles']['baseBackground']
    if not b: return 'no picture'
    return '; '.join('%s · %s · %s'%(f2(x['brightness']),f2(x['contrast']),f2(x['saturation'])) for x in b)
A(tab(['Game','Rank','Brightness','Contrast','Saturation','Art file'],[[L(d['id']),rk(d),f2(mv(d,'gameBackground','brightness')),f2(mv(d,'gameBackground','contrast')),f2(mv(d,'gameBackground','saturation')),artcell(d)] for d in data]))
A('')
A(f'{L(FR)} and {L(MM)} build the base background from two files (fire and postcards; mansion and sky), given in that order.')
A('')
A('### Reel window and symbols (measured)')
A('')
A(tab(['Game','Rank','Window brightness','Window contrast','Window saturation','Symbols brightness','Symbols saturation'],[[L(d['id']),rk(d),f2(mv(d,'reelWindow','brightness')),f2(mv(d,'reelWindow','contrast')),f2(mv(d,'reelWindow','saturation')),f2(mv(d,'symbols','brightness')),f2(mv(d,'symbols','saturation'))] for d in data]))
A('')
A('### Contrast between regions (measured)')
A('')
A('Luminance ratio of the brighter region to the darker one; 1.00 is no difference.')
A('')
A(tab(['Game','Rank','Symbols to window','Window to game background','Darker of the two'],[[L(d['id']),rk(d),f2(d['measured']['between']['symbolsVsReelWindow']['ratio']),f2(d['measured']['between']['reelWindowVsGameBackground']['ratio']),d['measured']['between']['reelWindowVsGameBackground']['darker'].replace('reel window','window').replace('game background','background')] for d in data]))
A('')
A('### Feature mode (read, with the art files\' measured brightness)')
A('')
def featcell(d):
    f=d['measured']['artFiles']['featureBackground']
    return '; '.join('%s %s'%(k,f2(v['brightness'])) for k,v in f.items()) if f else '–'
def basecell(d):
    b=d['measured']['artFiles']['baseBackground']
    return '; '.join(f2(x['brightness']) for x in b) if b else 'no picture'
KW={'recolour':'Recolour','regrade':'Regrade','new scene':'New scene','not seen':'Unknown'}
SEEN={CE:'in play',HE:'not seen',TC:'in play',CL:'in play',FR:'in play',CG:'in play and files',H7:'in play',MG:'files',MM:'files',GO:'files',LA:'files',MC:'in play',PB:'in play',LF_:'in play',SG:'in play',SC:'files'}
def seen(d):
    assert SEEN[d['id']]==d['read']['featureMode']['seen']; return SEEN[d['id']]
def kinds(d):
    k=[KW[x] for x in d['read']['featureMode']['kinds']]
    return k[0] if len(k)==1 else k[0]+' and '+k[1].lower()
A(tab(['Game','Rank','Change','Seen','Base file brightness','Feature file brightness'],[[L(d['id']),rk(d),kinds(d),seen(d),basecell(d),featcell(d)] for d in data]))
A('')
A('## The games, one by one')
A('')
A('In the same order. Descriptions are read from the pictures named in the data file; the screenshot each measure used is named at the end of each note. How each background is built and what moves is in the table above.')
A('')
for d in data:
    r=d['read']; t=d['theo']
    el=r['gameBackground']['elements']
    cav=(' '+r['caveat']) if r.get('caveat') else ''
    A(f"- **{LF(d['id'])}** ({d['provider']}; {EDN[t['sortEdition']]} edition, rank {t['sortRank']}). {r['gameBackground']['description']} {len(el)} group{'s' if len(el)>1 else ''}: {', '.join(el)}. **Reel window:** {r['reelWindow']['description']} **Feature mode:** {r['featureMode']['description']} Measured on `{os.path.basename(d['measured']['screenshot']['file'])}`.{cav}")
A('')
A('## Method and limits')
A('')
A('**Method, the same for all sixteen.**')
A('')
A('- **The picture.** One real screenshot of the base game at rest, from the run\'s `game-screens/`. We looked at it first and drew the crop boxes by eye; every box is in `documents/background-data.json`.')
A('- **Game background.** Boxes on the background outside the reel board, clear of the logo, the prize plaques and the buttons.')
A('- **Reel window.** Small boxes on bare window between the symbols.')
A('- **Symbols.** The centre half of every cell of the reel grid.')
A('- **Brightness.** Mean luma (0.2126 R + 0.7152 G + 0.0722 B on the stored values), from 0 to 1.')
A('- **Contrast.** The 95th minus the 5th percentile of that luma inside the region, from 0 to 1. The data file also holds the RMS contrast.')
A('- **Saturation.** Mean HSV saturation, (max − min) / max, from 0 to 1.')
A('- **Between two regions.** A WCAG-style ratio, (L1 + 0.05) / (L2 + 0.05), of the regions\' mean relative luminance, the brighter over the darker.')
A('- **Consistency with the art project.** Brightness, contrast and saturation use the formulas of Games-AI-art `tools/measure.py`. The difference: that tool measures a whole art file reduced to 160 px and weighted by its transparency; here every pixel of a crop of a screenshot counts. The "art file" figures are copied from each run\'s `art.json`.')
A('- **Elements.** A group is one kind of thing a viewer would name (sky, trees, lamps). Counted on the base-game screenshot; logo, prize plaques, buttons and characters on the reel frame are not counted.')
A('')
A('**Limits.**')
A('')
A(f'- **Sixteen games, five providers.** {s["leaders"]-n} leaders are not here, among them every game of Games Global, Aristocrat and White Hat Studios.')
A('- **One frame.** A screenshot is one moment. Backgrounds that move (' + join(L(i) for i in [FR,H7,MC]) + ') measure differently from frame to frame. Screens are desktop landscape captures; portrait layouts were not measured.')
A('- **Boxes by eye.** Another choice of boxes moves the figures a little. A symbol core holds some window where the symbol is thin, which lowers the symbols-to-window ratio; a window patch can touch a symbol\'s glow.')
A(f'- **Few real screens.** {L(HE)} and {L(MG)} have six real screens each and no feature in play. Features not seen in play, and read from the files instead: the free spins of {L(CG)}, and the feature backgrounds of {join(L(i) for i in [MM,GO,LA,SC])}.')
A(f'- **{L(GO)}** was read from the UK build of the game. That its art is the same as the US game the report ranks is inference.')
A('- **Motion** was not checked here; the motion lines repeat each run\'s own reading.')
A('- **Ranks.** Ten of the sixteen games are not among the 50 ranks of the November edition and are sorted on an older one, so the order mixes editions. The report\'s publisher says its data is a sample. A rank is not a measure of the art.')
md='\n'.join(doc)+'\n'
open(H+'documents/background-recommendations.md','w').write(md)
print(len(md),'chars')
