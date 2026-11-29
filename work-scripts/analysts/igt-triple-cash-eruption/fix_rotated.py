"""Work round extract.py turning TexturePacker `rotated` sprites upside down, inside one run's raw/ only.

Reads <run>/raw/.../sprites/sheet-*.json and the page each names. For every frame marked rotated, turns its
rectangle on the page by 180 degrees in place and saves the page again (lossless WebP or PNG, same name), so the
tool's cut comes out upright. Writes <run>/raw/_rotated-fix.json: the sprites turned, per page. Run once.
"""
import glob, json, os, sys
from PIL import Image
run = sys.argv[1]
base = glob.glob(os.path.join(run, "raw", "*", "studios", "interactive", "games", "*", "assets", "default", "default", "default", "sprites"))[0]
note = os.path.join(run, "raw", "_rotated-fix.json")
if os.path.exists(note):
    sys.exit("already done")
done = {}
for s in sorted(glob.glob(os.path.join(base, "sheet-*.json"))):
    d = json.load(open(s))
    turned = [(k, f["frame"]) for k, f in d["frames"].items() if f.get("rotated")]
    if not turned:
        continue
    page = os.path.join(base, d["meta"]["image"])
    if not os.path.exists(page):
        continue
    im = Image.open(page); im.load()
    for k, fr in turned:
        box = (fr["x"], fr["y"], fr["x"] + fr["h"], fr["y"] + fr["w"])
        im.paste(im.crop(box).transpose(Image.Transpose.ROTATE_180), box[:2])
    if page.endswith(".webp"):
        im.save(page, lossless=True)
    else:
        im.save(page)
    done[d["meta"]["image"]] = [k for k, _ in turned]
json.dump(done, open(note, "w"), indent=1)
print({k: len(v) for k, v in done.items()})
