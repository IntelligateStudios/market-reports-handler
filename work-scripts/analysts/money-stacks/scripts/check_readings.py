# Check analysis/*.json of a run against art.json: fields, coverage, hex values and their shares.
# usage: python3 -I check_readings.py <run>
import json, os, re, sys, glob
run = sys.argv[1]
art = json.load(open(os.path.join(run, "art.json")))
units = {u["id"]: u for u in art["units"]}
FIELDS = ["title", "role", "subject", "style", "rendering", "colour", "lighting", "ambience", "materials", "variants", "motion", "construction", "notes"]
def pal(m):
    return {p["hex"]: round(p["share"] * 100) for p in (m or {}).get("palette", [])}
allpal = {}
for u in art["units"]:
    for h, s in pal(u.get("measured")).items():
        allpal.setdefault(h, set()).add(s)
gamepal = pal(art["game"]["overall"])
for c, m in art["game"]["byCategory"].items():
    for h, s in pal(m).items():
        allpal.setdefault(h, set()).add(s)
read = {}
problems = 0
for f in sorted(glob.glob(os.path.join(run, "analysis", "*.json"))):
    if f.endswith("game.json"):
        continue
    for uid, r in json.load(open(f)).items():
        read[uid] = f
        if uid not in units:
            print("unknown unit", uid); problems += 1; continue
        if list(r) != FIELDS:
            print("fields", uid, list(r)); problems += 1
        p = pal(units[uid].get("measured"))
        text = " ".join(str(v) for v in r.values())
        for m in re.finditer(r"(#[0-9a-f]{6})(?:[^#%]{0,40}?(\d+)%)?", text):
            h, share = m.group(1), m.group(2)
            if h not in p:
                print("hex not in unit palette", uid, h); problems += 1
            elif share is not None and int(share) != p[h] and m.group(0).count(" ") < 6:
                print("share", uid, h, share, "table", p[h]); problems += 1
missing = [u for u in units if units[u]["category"] != "provider-ui" and u not in read]
extra = [u for u in read if units.get(u, {}).get("category") == "provider-ui"]
print("read", len(read), "| outside provider-ui", sum(1 for u in units.values() if u["category"] != "provider-ui"), "| missing", missing, "| provider-ui read", extra)
g = json.load(open(os.path.join(run, "analysis", "game.json")))
text = " ".join(str(v) for v in g.values())
for m in re.finditer(r"(#[0-9a-f]{6})(?:\s+(\d+)%)?", text):
    h, share = m.group(1), m.group(2)
    if h in gamepal:
        if share and int(share) != gamepal[h]:
            print("game share", h, share, gamepal[h]); problems += 1
    elif h in allpal:
        if share and int(share) not in allpal[h]:
            print("game share (unit)", h, share, allpal[h]); problems += 1
    else:
        print("game hex not measured", h); problems += 1
print("problems", problems)
