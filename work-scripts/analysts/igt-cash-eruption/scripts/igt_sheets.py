"""Reads IGT view-builder spritesheet JSON ({name: {frames: {n: {rect:{x,y,w,h}}}}}) under <run>/raw and writes,
beside each, <name>.tp.json in TexturePacker's shape ({frames: {name: {frame}}, meta: {image}}) so that
extract.py's generic reader cuts the named sprites. Writes nothing else."""
import json, os, sys
run = sys.argv[1]
n = 0
for root, _, files in os.walk(os.path.join(run, "raw")):
    for name in files:
        if not name.endswith("_spritesheet.json"):
            continue
        image = name[:-5] + ".png"
        if not os.path.isfile(os.path.join(root, image)):
            continue
        data = json.load(open(os.path.join(root, name)))
        frames = {}
        for sprite, body in data.items():
            fr = (body or {}).get("frames") or {}
            keys = sorted(fr, key=lambda k: int(k))
            for k in keys:
                r = fr[k].get("rect") or {}
                try:
                    box = {a: int(float(r[a])) for a in "xywh"}
                except (KeyError, ValueError):
                    continue
                if box["w"] <= 0 or box["h"] <= 0:
                    continue
                label = sprite.replace(".png", "") if len(keys) == 1 else f"{sprite.replace('.png','')}_{int(k)+1:04d}"
                frames[label] = {"frame": box}
        if frames:
            json.dump({"frames": frames, "meta": {"image": image}}, open(os.path.join(root, name[:-5] + ".tp.json"), "w"))
            n += len(frames)
            print(name, len(data), "sprites", len(frames), "frames")
print(n)
