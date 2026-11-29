import json,subprocess,re,sys
sys.path.insert(0,'/home/user/market-reports-handler/tools'); import ledger as L
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
PROV={"igt":["igt"],"lnw":["light-wonder","light-and-wonder","sg-digital","scientific-games","bally","wms","shuffle-master"],"gamesglobal":["games-global","triple-edge-studios","foxium","just-for-the-win","gameburger-studios","all41-studios","fortune-factory-studios","snowborn-games","stormcraft-studios","aurum-signature-studios","neon-valley-studios","slingshot-studios","pulse-8-studios","spinplay-games","gold-coin-studios","crazy-tooth-studio","alchemy-gaming","infinity-dragon-studios","oros-gaming","northern-lights-gaming","buck-stakes-entertainment","wishbone-games"],"whitehat":["white-hat-studios","blueprint-gaming","white-hat-gaming"],"octoplay":["octoplay"],"evolution":["netent","evolution","red-tiger","big-time-gaming"],"reelplay":["reelplay","reel-play"],"ags":["ags"],"inspired":["inspired-gaming","inspired","inspired-entertainment"],"aristocrat":["aristocrat"]}
def code(u):
    r=subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code} %{url_effective}","-L","--max-time","20","-A",UA,u],capture_output=True,text=True)
    return r.stdout
def page(u):
    return subprocess.run(["curl","-s","-L","--max-time","25","-A",UA,u],capture_output=True,text=True).stdout
q=L.queue(L.load())
for row in q:
    if row["status"] in("blocked","running"): continue
    g=L.by_id(L.load(),row["game"]); slug=L.slug(g["name"]); found=None
    for p in PROV.get(g["providerKey"],[g["providerKey"]]):
        u=f"https://slotslaunch.com/{p}/{slug}"
        if code(u).startswith("200"): found=u;break
    if not found: print(f"{row['position']:>2} {row['game']:<52} NOT LISTED (guessed slugs)");continue
    html=page(found); m=re.search(r'slotslaunch\.com/game/(\d+)|data-game-id="(\d+)"|/game/(\d+)',html)
    gid=next((x for x in (m.groups() if m else []) if x),None)
    res=code(f"https://slotslaunch.com/game/{gid}") if gid else "no id in page"
    geo="GEO-REFUSED" if "forbidden-geo" in res else ("frame ok" if res.startswith("200") else res[:60])
    print(f"{row['position']:>2} {row['game']:<52} {found.split('.com/')[1]:<60} id {gid} {geo}")
