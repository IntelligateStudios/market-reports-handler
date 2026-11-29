"""Give the hashed files of IGT's client their own names again, inside one run's raw/ folder, so the generic reader can cut them.

Reads <run>/raw/.../TripleCashEruption/assets/default/default/default/{spine,sprites,bmfonts}.
Writes there: each Spine 4 .atlas as <name>.atlas in the older xy/size form the reader parses, each page image under the
name its atlas gives it (matched by pixel size), each TexturePacker sheet of the sprites bundle as its own .json beside
its image, the bitmap-font pages under the names their .xml gives. Writes <run>/raw/_renamed.json: hashed name -> name.
"""
import collections, glob, json, os, re, sys
from PIL import Image

run = sys.argv[1]
base = glob.glob(os.path.join(run, "raw", "*", "studios", "interactive", "games", "*", "assets", "default", "default", "default"))[0]
prefer = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
renamed = {}

def size_of(f):
    with Image.open(f) as im:
        return im.size

def take(folder, wanted):
    """wanted: [(name, (w, h))] -> rename files of the folder by size."""
    by = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(base, folder, "*.webp")) + glob.glob(os.path.join(base, folder, "*.png"))):
        if re.fullmatch(r"[0-9a-f]{8}\.(webp|png)", os.path.basename(f)):
            by[size_of(f)].append(f)
    for name, size in wanted:
        files = by[size]
        if not files:
            print("no file for", name, size)
            continue
        pick = files[0]
        if name in prefer:
            pick = [f for f in files if os.path.basename(f).startswith(prefer[name])][0]
        files.remove(pick)
        target = os.path.join(os.path.dirname(pick), name)
        os.rename(pick, target)
        renamed[os.path.relpath(pick, base)] = os.path.relpath(target, base)
    for size, files in by.items():
        for f in files:
            print("left without a name:", os.path.relpath(f, base), size)

# Spine atlases
wanted = []
for a in sorted(glob.glob(os.path.join(base, "spine", "*.atlas"))):
    if not re.fullmatch(r"[0-9a-f]{8}\.atlas", os.path.basename(a)):
        continue
    out, first, page = [], None, None
    lines = open(a).read().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            out.append(""); page = None; i += 1; continue
        if page is None:
            page = line.strip(); first = first or page
            out.append(page); i += 1
            while i < len(lines) and ":" in lines[i]:
                if lines[i].startswith("size:"):
                    wanted.append((page, tuple(map(int, lines[i][5:].split(",")))))
                out.append(lines[i]); i += 1
            continue
        name = line; i += 1; props = {}
        while i < len(lines) and ":" in lines[i] and lines[i].strip():
            k, v = lines[i].split(":", 1); props[k.strip()] = v.strip(); i += 1
        x, y, w, h = props["bounds"].split(",")
        out += [name, "  rotate: " + ("true" if props.get("rotate") in ("90", "true") else "false"), f"  xy: {x}, {y}", f"  size: {w}, {h}"]
        if props.get("rotate") not in (None, "90", "true", "false"):
            print("odd rotate", name, props["rotate"])
    stem = re.sub(r"(_\d+)?_(png|jpg)\.webp$", "", first)
    target = os.path.join(os.path.dirname(a), stem + ".atlas")
    open(target, "w").write("\n".join(out) + "\n")
    os.remove(a)
    renamed[os.path.relpath(a, base)] = os.path.relpath(target, base)
take("spine", wanted)

# TexturePacker bundle
wanted = []
for b in glob.glob(os.path.join(base, "sprites", "*.json")):
    data = json.load(open(b))
    if not all(isinstance(v, dict) and "frames" in v for v in data.values()):
        continue
    for name, sheet in data.items():
        json.dump(sheet, open(os.path.join(base, "sprites", "sheet-" + name), "w"))
        wanted.append((sheet["meta"]["image"], (sheet["meta"]["size"]["w"], sheet["meta"]["size"]["h"])))
take("sprites", wanted)

# bitmap fonts
wanted = []
for x in glob.glob(os.path.join(base, "bmfonts", "*.xml")):
    t = open(x).read()
    for m in re.finditer(r'<page[^>]*file="([^"]+)"', t):
        s = re.search(r'scaleW="(\d+)" scaleH="(\d+)"', t)
        wanted.append((m.group(1), (int(s.group(1)), int(s.group(2)))))
take("bmfonts", wanted)
json.dump(renamed, open(os.path.join(run, "raw", "_renamed.json"), "w"), indent=1)
print(len(renamed), "renamed")
