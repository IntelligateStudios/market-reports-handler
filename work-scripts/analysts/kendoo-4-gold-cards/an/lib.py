# Helper for writing this run's analysis files: adds the measured palette to each colour reading and the
# skeleton's own animation names and lengths to each motion reading, so those figures come from art.json and
# manifest.json and not from memory.
import json, os
F = ["title", "role", "subject", "style", "rendering", "colour", "lighting", "ambience", "materials", "variants", "motion", "construction", "notes"]

def load(run):
    a = json.load(open(run + "/art.json")); m = json.load(open(run + "/manifest.json"))
    return {u["id"]: u for u in a["units"]}, {s["name"]: s for s in m["spines"]}

def write(run, group, entries):
    units, spines = load(run)
    out = {}
    for uid, e in entries.items():
        assert uid in units, uid
        e = dict(e)
        for f in F:
            e.setdefault(f, "")
        u = units[uid]
        pal = u["measured"].get("palette") or []
        if pal:
            e["colour"] = (e["colour"] + " " if e["colour"] else "") + "Measured: " + ", ".join(f"{p['hex']} {round(p['share']*100)}%" for p in pal[:4]) + "."
        s = spines.get(u["name"])
        if s and s["animations"]:
            an = s["animations"]
            shown = ", ".join(f"{x['name']} ({x['seconds']} s)" for x in an[:8]) + (f" and {len(an)-8} more" if len(an) > 8 else "")
            e["motion"] = (e["motion"] + " " if e["motion"] else "") + f"Spine {s['version']} skeleton, {s['bones']} bones, {s['slots']} slots, {len(an)} animations as the file names them: {shown}."
        out[uid] = {f: e[f] for f in F}
    os.makedirs(run + "/analysis", exist_ok=True)
    json.dump(out, open(f"{run}/analysis/{group}.json", "w"), indent=1, ensure_ascii=False)
    print(group, len(out))
