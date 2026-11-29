#!/usr/bin/env python3
"""Small pictures of each game's background and reel background, for the summary's Backgrounds table.

    python3 -I tools/background_thumbs.py [--art ../Games-AI-art]

Reads:  documents/background-data.json (each game's run, its base-game screenshot, the reel grid box, and
        `measured.artFiles`: the base background and reel backing art files by component), and in Games-AI-art
        runs/<run>/components/<component>.png (cut from the run's textures by its `extract.py`) and the screenshot.
Writes: documents/backgrounds/<game id>-game[-2].webp and <game id>-reels.webp, and documents/backgrounds/index.json
        saying for each picture whether it is the art file or a cut from the screen.
The art file is used where the run has one; otherwise the screenshot (whole for the background, the reel grid box
for the reels). A background art file narrower than it is tall is a strip the game repeats or stretches (Octoplay),
not the background as seen, so the screen is used for it too. A missing component is named, and the screen is used.
"""
import argparse
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "documents" / "background-data.json"
OUT = ROOT / "documents" / "backgrounds"
GAME_BOX = (240, 150)
REEL_BOX = (160, 120)


def save(img, box, path):
    img = img.copy()
    img.thumbnail(box, Image.LANCZOS)
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGBA")
    img.save(path, "WEBP", quality=72, method=6)
    return {"file": path.name, "width": img.width, "height": img.height}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--art", default=str(ROOT.parent / "Games-AI-art"))
    art = Path(ap.parse_args().art)
    OUT.mkdir(exist_ok=True)
    index, notes = {}, []
    for g in json.loads(DATA.read_text())["games"]:
        run = art / "runs" / g["run"]
        m = g["measured"]
        files = m.get("artFiles") or {}
        shot = Image.open(art / m["screenshot"]["file"])
        entry = {"game": [], "reels": None}
        bases = files.get("baseBackground") or []
        for n, b in enumerate(bases, 1):
            src = run / "components" / (b["component"] + ".png")
            if not src.exists():
                notes.append(f"{g['id']}: {src.relative_to(art)} missing, screen used")
                continue
            if b.get("width") and b.get("height") and b["width"] < b["height"]:
                notes.append(f"{g['id']}: {b['component']} is a strip ({b['width']}x{b['height']}), screen used")
                continue
            name = f"{g['id']}-game{'' if n == 1 else f'-{n}'}.webp"
            entry["game"].append({**save(Image.open(src), GAME_BOX, OUT / name), "from": "art file", "component": b["component"]})
        if not entry["game"]:
            entry["game"] = [{**save(shot, GAME_BOX, OUT / f"{g['id']}-game.webp"), "from": "screen", "component": None}]
        reel = files.get("reelBacking")
        src = run / "components" / (reel["component"] + ".png") if reel else None
        if src is not None and src.exists():
            entry["reels"] = {**save(Image.open(src), REEL_BOX, OUT / f"{g['id']}-reels.webp"), "from": "art file", "component": reel["component"]}
        else:
            if src is not None:
                notes.append(f"{g['id']}: {src.relative_to(art)} missing, screen used")
            x0, y0, x1, y1 = m["boxes"]["reelGrid"]
            sx = shot.width / m["screenshot"]["width"]
            sy = shot.height / m["screenshot"]["height"]
            crop = shot.crop((round(x0 * sx), round(y0 * sy), round(x1 * sx), round(y1 * sy)))
            entry["reels"] = {**save(crop, REEL_BOX, OUT / f"{g['id']}-reels.webp"), "from": "screen", "component": None}
        index[g["id"]] = entry
    (OUT / "index.json").write_text(json.dumps(index, indent=1) + "\n")
    size = sum(p.stat().st_size for p in OUT.glob("*.webp"))
    print(f"{len(index)} games, {len(list(OUT.glob('*.webp')))} pictures, {size / 1024:.0f} KB in documents/backgrounds/.")
    for n in notes:
        print(n)


if __name__ == "__main__":
    main()
