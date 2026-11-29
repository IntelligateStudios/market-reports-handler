# Fetch every art file the game's three asset manifests name (no sounds) from the public CDN into <out>/,
# keeping the server's paths. Reads the manifests from the CDN; writes <out>/<host>/<path> and <out>/fetched.json.
import json, os, re, subprocess, sys
out = sys.argv[1]
HOST = "ogs-cdn-usnj.nyxop.net"
BASE = f"https://{HOST}/html5/hnempgrand/"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
log = []
def get(rel):
    target = os.path.join(out, HOST, "html5/hnempgrand", rel)
    if os.path.exists(target):
        return open(target, "rb").read()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    r = subprocess.run(["curl", "-s", "-A", UA, "-o", target, "-w", "%{http_code}", BASE + rel], capture_output=True, text=True)
    ok = r.stdout.strip() == "200"
    log.append({"path": rel, "status": r.stdout.strip(), "bytes": os.path.getsize(target) if os.path.exists(target) else 0})
    if not ok:
        os.path.exists(target) and os.remove(target)
        return None
    return open(target, "rb").read()
for scope in ("desktop", "shared", "mul"):
    m = json.loads(get(f"assets/{scope}/manifest.json"))
    for key, v in m.items():
        t = v.get("type")
        if t == "sound":
            continue
        rel = f"assets/{scope}/" + v["path"]
        body = get(rel)
        if body is None:
            continue
        folder = os.path.dirname(rel)
        if t in ("rsspritesheet", "sdffont"):
            try:
                d = json.loads(body)
            except ValueError:
                continue
            names = set()
            packs = d.get("textures") if isinstance(d.get("textures"), list) else [d]
            for p in packs:
                if isinstance(p, dict):
                    img = (p.get("meta") or {}).get("image") or p.get("image")
                    img and names.add(img)
                    for rel2 in (p.get("meta") or {}).get("related_multi_packs") or []:
                        names.add(rel2)
            for im in d.get("images") or []:
                if isinstance(im, str) and not im.startswith("data:"):
                    fmt = (v.get("formats") or ["png"])[0]
                    if not (get(folder + "/" + im.lower() + "." + fmt) or get(folder + "/" + im.lower() + ".png") or get(folder + "/" + im.lower() + ".webp")):
                        print("no image for", rel, im)
            if t == "sdffont":
                get(rel[:-5] + ".png")
            for pg in d.get("pages") or []:
                names.add(pg if isinstance(pg, str) else pg.get("file", ""))
            for n in names:
                if n:
                    b2 = get(folder + "/" + n.lower()) or get(folder + "/" + n)
                    if n.endswith(".json") and b2:
                        try:
                            img = json.loads(b2).get("meta", {}).get("image")
                            img and (get(folder + "/" + img.lower()) or get(folder + "/" + img))
                        except ValueError:
                            pass
        elif t == "spine":
            get(rel[: -len(".atlas")] + ".json")
            for line in body.decode("utf-8", "replace").splitlines():
                line = line.strip()
                if re.search(r"\.(png|webp|jpg)$", line, re.I):
                    get(folder + "/" + line.lower()) or get(folder + "/" + line)
        elif t == "model":
            try:
                d = json.loads(body)
                for b in (d.get("buffers") or []) + (d.get("images") or []):
                    u = b.get("uri")
                    if u and not u.startswith("data:"):
                        get(folder + "/" + u.lower()) or get(folder + "/" + u)
            except ValueError:
                pass
json.dump(log, open(os.path.join(out, "fetched.json"), "w"), indent=1)
bad = [e for e in log if e["status"] != "200"]
print(len(log), "requests,", len(bad), "not served"); [print("  ", e["status"], e["path"]) for e in bad]
