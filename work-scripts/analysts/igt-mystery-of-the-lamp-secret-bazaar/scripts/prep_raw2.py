"""Second form of prep_raw.py, after extract.py learnt to turn rotated sprites (26 Nov 2026). Inside <run>/raw only:
puts every page the first form rewrote back as shipped (<page>.orig -> <page>), removes the first form's *.tp.json,
then writes beside each page of the TexturePacker bundle (sprites/index.<hash>.json, several atlases in one file,
hashed page names) its own <page>.tp.json with the frames as shipped (rotated flags kept), and beside each Spine 4
.atlas (`bounds:x,y,w,h`, `rotate:90`) a <name>.v3.atlas in the older xy/size/rotate form the generic reader parses,
with the hashed page names. Writes nothing outside <run>/raw."""
import json, os, re, sys
run = sys.argv[1]
raw = os.path.join(run, "raw")

def hashed(folder, plain):
    stem, ext = plain.rsplit(".", 1)
    for f in os.listdir(folder):
        if re.fullmatch(re.escape(stem) + r"\.[0-9a-f]{6}\." + ext, f):
            return f
    return None

n = rot = 0
for root, _, files in os.walk(raw):
    for name in files:
        path = os.path.join(root, name)
        if name.endswith(".orig"):
            os.replace(path, path[:-5])
        elif name.endswith(".tp.json") or name.endswith(".v3.atlas"):
            os.remove(path)
for root, _, files in os.walk(raw):
    for name in sorted(files):
        path = os.path.join(root, name)
        if re.fullmatch(r"index\.[0-9a-f]{6}\.json", name) and root.endswith("sprites"):
            for atlas in json.load(open(path)).values():
                page = hashed(root, atlas["meta"]["image"])
                frames = {k: {"frame": v["frame"], "rotated": bool(v.get("rotated"))} for k, v in atlas["frames"].items()}
                json.dump({"frames": frames, "meta": {"image": page}}, open(os.path.join(root, page.rsplit(".", 1)[0] + ".tp.json"), "w"))
                n += len(frames); rot += sum(f["rotated"] for f in frames.values())
        elif name.endswith(".atlas") and "MysteryOfTheLamp" in root:
            out, blank, region = [], True, None
            for line in open(path, encoding="utf-8").read().splitlines():
                if not line.strip():
                    out.append(""); blank = True; region = None; continue
                if blank:
                    out.append(hashed(root, line.strip()) or line.strip()); blank = False; continue
                if ":" not in line:
                    region = line.strip(); out.append(region); n += 1; continue
                k, v = [p.strip() for p in line.split(":", 1)]
                if region is None:
                    out.append(line); continue
                if k == "bounds":
                    x, y, w, h = v.split(",")
                    out += [f"  xy: {x}, {y}", f"  size: {w}, {h}"]
                elif k == "rotate":
                    assert v in ("90", "true", "false"), (name, region, v)
                    out.append("  rotate: " + ("false" if v == "false" else "true")); rot += v != "false"
            open(path[:-6] + ".v3.atlas", "w").write("\n".join(out) + "\n")
print(n, "sprites named;", rot, "stored rotated")
