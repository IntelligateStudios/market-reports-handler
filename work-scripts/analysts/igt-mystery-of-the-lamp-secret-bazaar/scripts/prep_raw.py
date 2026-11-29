"""Reads <run>/raw of this IGT game (a multi-atlas TexturePacker index.json with hashed page names, and Spine 4.x
.atlas files with `bounds:` lines) and writes, beside each page, <page>.tp.json in the single-atlas TexturePacker
shape extract.py's generic reader cuts. A sprite stored rotated gets an upright copy in a strip added under its page
(the page file is rewritten lossless; the shipped file is kept beside it as <page>.orig), so the reader's own turn of
rotated sprites is never used. argv: <run> <tp turn> <atlas turn>, turns being Pillow names (ROTATE_90 or ROTATE_270).
Writes nothing outside <run>/raw."""
import json, os, re, sys, collections
from PIL import Image

run, tp_turn, at_turn = sys.argv[1], sys.argv[2], sys.argv[3]
raw = os.path.join(run, "raw")
pages = collections.defaultdict(list)  # page file -> [(name, x, y, w, h, rotated, turn)]


def hashed(folder, plain):
    stem, ext = plain.rsplit(".", 1)
    for f in os.listdir(folder):
        if re.fullmatch(re.escape(stem) + r"\.[0-9a-f]{6}\." + ext, f):
            return os.path.join(folder, f)
    return None


for root, _, files in os.walk(raw):
    for name in files:
        path = os.path.join(root, name)
        if re.fullmatch(r"index\.[0-9a-f]{6}\.json", name) and root.endswith("sprites"):
            for atlas in json.load(open(path)).values():
                page = hashed(root, atlas["meta"]["image"])
                if not page:
                    print("no page for", atlas["meta"]["image"]); continue
                for sprite, f in atlas["frames"].items():
                    fr = f["frame"]
                    pages[page].append((sprite, fr["x"], fr["y"], fr["w"], fr["h"], bool(f.get("rotated")), tp_turn))
        elif name.endswith(".atlas") and "MysteryOfTheLamp" in root:
            page = None; region = None; blank = True
            for line in open(path, encoding="utf-8").read().splitlines():
                if not line.strip():
                    blank = True; continue
                if blank and ":" not in line and re.search(r"\.(webp|png|jpg)$", line.strip()):
                    page = hashed(root, line.strip()); region = None; blank = False
                    if not page: print("no page for", line)
                    continue
                blank = False
                if ":" not in line:
                    region = {"name": line.strip()}
                    continue
                k, v = [p.strip() for p in line.split(":", 1)]
                if region is None:
                    continue
                if k == "bounds":
                    x, y, w, h = map(int, v.split(","))
                    region["b"] = (x, y, w, h)
                    region["rot"] = False
                    if page: pages[page].append(region)
                elif k == "rotate":
                    region["rot"] = v in ("true", "90")
                    if v not in ("true", "90", "false"): print("odd rotate", v, region["name"])

total = rot = 0
for page, items in pages.items():
    orig = page + ".orig"
    if not os.path.exists(orig):
        os.replace(page, orig)
    im = Image.open(orig); im.load()
    rows = []
    for it in items:
        if isinstance(it, dict):
            x, y, w, h = it["b"]; rows.append((it["name"], x, y, w, h, it["rot"], at_turn))
        else:
            rows.append(it)
    frames = {}
    turned = [r for r in rows if r[5]]
    W, H = im.size
    if turned:
        cw = max([W] + [r[3] for r in turned])
        x0 = 0; y0 = H + 2; shelf = 0; places = []
        for r in sorted(turned, key=lambda r: -r[4]):
            if x0 + r[3] > cw:
                x0 = 0; y0 += shelf + 2; shelf = 0
            places.append((r, x0, y0)); x0 += r[3] + 2; shelf = max(shelf, r[4])
        canvas = Image.new(im.mode if im.mode in ("RGB", "RGBA") else "RGBA", (cw, y0 + shelf), 0)
        canvas.paste(im.convert(canvas.mode), (0, 0))
        for r, px, py in places:
            piece = im.crop((r[1], r[2], r[1] + r[4], r[2] + r[3])).transpose(getattr(Image.Transpose, r[6]))
            assert piece.size == (r[3], r[4]), (r, piece.size)
            canvas.paste(piece.convert(canvas.mode), (px, py))
            frames[r[0]] = {"frame": {"x": px, "y": py, "w": r[3], "h": r[4]}, "rotated": False}
        canvas.save(page, lossless=True)
    else:
        import shutil; shutil.copyfile(orig, page)
    for r in rows:
        if not r[5]:
            frames[r[0]] = {"frame": {"x": r[1], "y": r[2], "w": r[3], "h": r[4]}, "rotated": False}
    json.dump({"frames": frames, "meta": {"image": os.path.basename(page)}}, open(page.rsplit(".", 1)[0] + ".tp.json", "w"))
    total += len(frames); rot += len(turned)
    print(os.path.basename(page), len(frames), "sprites,", len(turned), "stored rotated")
print(total, "sprites on", len(pages), "pages;", rot, "stored rotated")
