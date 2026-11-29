#!/usr/bin/env python3
"""Lay the files Light & Wonder's client served out so that tools/extract.py's `generic` reader can cut them.

    python3 -I prepare_raw.py <served raw dir> <prepared raw dir>

Why. This client (PixiJS, "Red 7 Exporter" sheets, Spine 4.1 atlases) ships three things the generic reader
does not read: sprite sheets in the Red 7 / EaselJS shape (`images`, `frames` as number rows, `animations` as
the names), Spine atlases in the 4.x shape (`bounds:` instead of `xy:`/`size:`), and several files of the same
name in different folders (three `skeleton.webp.json`, two `wolf_v02.webp`), which the reader would write over
one another. Image bytes are copied unchanged; only where a file sits and the cutting lists are rewritten:
  - a Red 7 sheet `X-hd.json` with pages `X-hd-0..n`  ->  sheets/<X>/p<k>/<X>.webp + <X>.json (TexturePacker
    shape, each frame under its animation's name, a numbered name where an animation has several frames)
  - a Spine folder `spines/<F>/1/`  ->  spines/<F>/<F>.json (the skeleton as shipped) and, per page,
    spines/<F>/p<k>/<F>.webp + <F>.atlas (old atlas shape, same regions)
  - the twelve Noto Sans distance-field font pages -> fonts-sdf/<style>/notosans.png + a one-frame list
  - everything else that is an image keeps its served path.
Not copied: sounds, scripts, the Spanish wheel sheet (`translatedwheel/es_es`, the same frames as en_gb with
Spanish lettering; an English session does not load it).
Writes <prepared>/_prepared.json: each prepared file, the served path it came from and its sha1.
"""
import hashlib, json, os, re, shutil, sys

served, out = sys.argv[1], sys.argv[2]
log = []


def put(src, rel, derived=None):
    target = os.path.join(out, rel)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    if derived is None:
        shutil.copyfile(src, target)
    else:
        with open(target, "w") as f:
            f.write(derived)
    log.append({"prepared": rel, "served": os.path.relpath(src, served), "derived": derived is not None, "sha1": hashlib.sha1(open(target, "rb").read()).hexdigest()})


def find_image(folder, base):
    for name in os.listdir(folder):
        stem, ext = os.path.splitext(name)
        if stem.lower() == base.lower() and ext.lower() in (".webp", ".png", ".jpg"):
            return os.path.join(folder, name)
    return None


handled = set()
for root, _, files in os.walk(served):
    if "es_es" in root:
        handled.update(os.path.join(root, f) for f in files)
        continue
    for name in sorted(files):
        file = os.path.join(root, name)
        low = name.lower()
        if low.endswith(".json") and name != "_index.json":
            try:
                d = json.load(open(file, encoding="utf-8"))
            except ValueError:
                continue
            if isinstance(d, dict) and isinstance(d.get("images"), list) and isinstance(d.get("frames"), list) and "animations" in d:
                unit = re.sub(r"-?hd$", "", name[:-5]) or name[:-5]
                unit = {"settings": "settings-menu"}.get(unit, unit)
                names = {}
                for anim, a in d["animations"].items():
                    fr = a["frames"] if isinstance(a, dict) else a
                    for k, idx in enumerate(fr):
                        names.setdefault(idx, anim if len(fr) == 1 else f"{anim}_{k:02d}")
                pages = {}
                for idx, fr in enumerate(d["frames"]):
                    x, y, w, h, img = fr[:5]
                    entry = {"filename": names.get(idx, f"frame_{idx:02d}"), "frame": {"x": x, "y": y, "w": w, "h": h}, "rotated": False}
                    if len(fr) >= 11:
                        entry["sourceSize"] = {"w": fr[7], "h": fr[8]}
                        entry["spriteSourceSize"] = {"x": fr[9], "y": fr[10], "w": w, "h": h}
                    pages.setdefault(img, []).append(entry)
                for img, frames in sorted(pages.items()):
                    src = find_image(root, d["images"][img])
                    if not src:
                        print("no page image:", file, d["images"][img])
                        continue
                    ext = os.path.splitext(src)[1].lower()
                    put(src, f"sheets/{unit}/p{img:02d}/{unit}{ext}")
                    put(file, f"sheets/{unit}/p{img:02d}/{unit}.json", json.dumps({"frames": frames, "meta": {"image": unit + ext, "from": name}}, indent=1))
                    handled.add(src)
                handled.add(file)
            elif isinstance(d, dict) and "atlas" in d and "glyphs" in d:
                src = find_image(root, name[:-5])
                style = name[:-5].replace("notosans-", "")
                if src:
                    w, h = d["atlas"]["width"], d["atlas"]["height"]
                    put(src, f"fonts-sdf/{style}/notosans.png")
                    put(file, f"fonts-sdf/{style}/notosans.json", json.dumps({"frames": [{"filename": name[:-5], "frame": {"x": 0, "y": 0, "w": w, "h": h}}], "meta": {"image": "notosans.png", "from": name}}))
                    handled.update((src, file))
            elif isinstance(d, dict) and "skeleton" in d and "bones" in d:
                handled.add(file)  # placed with its atlas below
        elif low.endswith(".atlas"):
            folder = os.path.basename(os.path.dirname(root)) if os.path.basename(root) in ("1", "0.5") else os.path.basename(root)
            text = open(file, encoding="utf-8").read()
            page, region, pages = None, None, []
            for line in text.splitlines():
                s = line.strip()
                if not s:
                    page = None
                    continue
                if page is None or (":" not in s and re.search(r"\.(png|webp|jpg)$", s, re.I)):
                    page = {"image": s, "regions": []}
                    pages.append(page)
                    region = None
                elif ":" not in s:
                    region = {"name": s}
                    page["regions"].append(region)
                elif region is not None:
                    k, v = [p.strip() for p in s.split(":", 1)]
                    region[k] = [p.strip() for p in v.split(",")]
            for k, page in enumerate(pages):
                src = find_image(root, os.path.splitext(page["image"])[0])
                if not src:
                    print("no page image:", file, page["image"])
                    continue
                ext = os.path.splitext(src)[1].lower()
                lines = [f"{folder}{ext}", "format: RGBA8888", "filter: Linear,Linear", "repeat: none"]
                for r in page["regions"]:
                    x, y, w, h = r["bounds"]
                    rot = r.get("rotate", ["false"])[0] in ("90", "true")
                    off = r.get("offsets")
                    lines += [r["name"], f"  rotate: {'true' if rot else 'false'}", f"  xy: {x}, {y}", f"  size: {w}, {h}", f"  orig: {off[2]}, {off[3]}" if off else f"  orig: {w}, {h}", f"  offset: {off[0]}, {off[1]}" if off else "  offset: 0, 0", "  index: -1"]
                put(src, f"spines/{folder}/p{k:02d}/{folder}{ext}")
                put(file, f"spines/{folder}/p{k:02d}/{folder}.atlas", "\n".join(lines) + "\n")
                handled.add(src)
            handled.add(file)
            sk = file[: -len(".atlas")] + ".json"
            if os.path.isfile(sk):
                put(sk, f"spines/{folder}/{folder}.json")
                handled.add(sk)
for root, _, files in os.walk(served):
    for name in sorted(files):
        file = os.path.join(root, name)
        if file in handled or not name.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".woff", ".woff2", ".ttf", ".otf", ".gltf")):
            continue
        rel = os.path.relpath(file, served)
        if "wheel3d_sp" in rel and name.lower().endswith(".jpg"):
            rel = os.path.join(os.path.dirname(rel), "WheelWegesCol_01_sp.jpg")
        put(file, "served/" + rel)
json.dump(log, open(os.path.join(out, "_prepared.json"), "w"), indent=1)
print(len(log), "files prepared;", sum(1 for e in log if e["derived"]), "cutting lists written")
