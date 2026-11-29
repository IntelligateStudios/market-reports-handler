import sys
p=sys.argv[1]+'read_data.py';s=open(p).read()
a="elements=['navy walls','tall windows left and right','round vault door','floor','starry band with the Super Wheel'],"
assert a in s; s=s.replace(a,"elements=['navy walls','tall windows left and right','round vault door','starry band with the Super Wheel'],")
open(p,'w').write(s)
p=sys.argv[1]+'build_doc.py';s=open(p).read()
a="summary={'games':len(data),'leaders':57,"
assert a in s; s=s.replace(a,"summary={'games':len(data),'leaders':57,'leadersNotAnalysed':57-len(data),")
a=" 'summary':summary,'games':data}"
assert a in s
s=s.replace(a,''' 'recommendations':[
  {'n':1,'instruction':'Make the reel window the darkest, quietest part of the screen.','target':{'reelWindowBrightnessAtMost':0.18,'reelWindowContrastAtMost':0.17,'darkerThanGameBackground':True},'evidence':['summary.reelWindowBrightnessAtMost0.18','summary.reelWindowContrastAtMost0.17','summary.reelWindowDarkerThanGameBackground','summary.reelWindowContrastBelowGameBackground']},
  {'n':2,'instruction':'Separate the symbols from the window by about 4:1 in luminance, or by opposite hue.','target':{'symbolsVsReelWindowRatioAtLeast':4,'onAColouredWindowWithOppositeHue':2.7},'evidence':['summary.symbolsVsReelWindowRange','summary.symbolsVsReelWindowMedian','summary.symbolsVsReelWindowAtLeast3.99']},
  {'n':3,'instruction':'Keep the game background darker than the symbols; under a bright scene, darken the window hard.','target':{'gameBackgroundBrightness':[0.10,0.40],'underABrightSceneWindowToBackgroundRatioAtLeast':5},'evidence':['summary.symbolsBrighterThanGameBackground','summary.gameBackgroundBrightnessRangeWhereSymbolsBrighter','summary.symbolsBrightnessRange']},
  {'n':4,'instruction':'Five groups of elements at most, at the sides and the top.','target':{'elementGroupsAtMost':5},'evidence':['summary.elementCountRange','summary.backgroundTypes']},
  {'n':5,'instruction':'One hue can be saturated to the top if it stays dark; several hues cannot.','target':{'singleHue':{'saturationAtLeast':0.9,'brightnessAtMost':0.30},'severalHues':{'saturation':[0.45,0.75]}},'evidence':['summary.gameBackgroundSaturationAtLeast0.88','summary.gameBackgroundSaturationBelow0.88','summary.otherPaintedScenesSaturationRange']},
  {'n':6,'instruction':'For a feature mode, keep the composition and change the colour; paint a new scene only for the main bonus.','target':'pattern','evidence':['summary.featureMode','games[].measured.artFiles']},
  {'n':7,'instruction':'Use a see-through window only to show a feature object, and tint it dark.','target':{'tintedWindowBrightnessAtMost':0.15},'evidence':['summary.seeThroughWindows']}],
 'recommendationsNote':'Our inference from sixteen games; not findings about the market.',
 'summary':summary,'games':data}''')
open(p,'w').write(s)
