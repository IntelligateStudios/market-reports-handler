#!/usr/bin/env python3
"""Pictures for the summary's Backgrounds table: each game's screens, background and reel background.

    python3 -I tools/background_thumbs.py [--art ../Games-AI-art] [--only <game id>,...]

Reads:  documents/background-data.json (each game of `games` and of `boardGames`: its run, the base-game screenshot the measures were taken on, the
        reel grid box, and `measured.artFiles`: the base background and reel backing art files by component), and in
        Games-AI-art runs/<run>/game-screens/index.json with its screens, and runs/<run>/components/<component>.png
        (cut from the run's textures by its `extract.py`).
Writes: documents/backgrounds/<game id>-{loading,rest,play,game[-2],reels}.webp; documents/backgrounds/index.json
        (for each picture: its source file, caption and whether it is an art file, a screen or a cut from the screen);
        and, in documents/background-recommendations.md, the section "What the backgrounds are (read)" from its
        heading to the end of its first table, and the section "What the board games' backgrounds are (read)" the
        same way when the document has it: the picture columns rebuilt, the written columns kept.

With --only, only the named games' pictures are made again; the other games keep their pictures and their entries
in index.json (a run's components/ is not kept in git, so an older run's pictures cannot always be remade).

The three screens are the ones each game's art report shows:
- loading: the first screen named or captioned as loading or preloader, else the first intro screen ("intro");
- base game at rest: the base-game screenshot the measures were taken on;
- base game: the first base-game screen after it with the reels landed (a spin, a win), else the first one turning
  (from the whole list when none comes after it).
Background and reel background are the game's own art files where the run has one; otherwise a cut from the
at-rest screenshot (whole for the background, the reel grid box for the reels). A background art file narrower than
it is tall is a strip the game repeats or stretches (Octoplay), not the background as seen, so the screen is used.
"""
import argparse
import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "documents" / "background-data.json"
DOC = ROOT / "documents" / "background-recommendations.md"
OUT = ROOT / "documents" / "backgrounds"
SCREEN_BOX = (213, 120)
GAME_BOX = (240, 150)
REEL_BOX = (160, 120)
HEADING = "### What the backgrounds are (read)"
INTRO = (
    "Each row shows the game as its art report does: the loading screen (or the intro page where no loading screen was"
    " caught, marked \"intro\"), the base game at rest (the screenshot the measures below were taken on) and the base game"
    " in play. Then the game's own background and reel backing art files, as shipped, at small size; \"screen\" marks a cut"
    " from the at-rest screenshot, used where the game ships no single picture of that part or ships its background as a"
    " strip it repeats. The grey reel backings of The Lucky Fella and Super Cash Boost are shown as shipped; on screen they"
    " look darker and coloured, so the game probably tints them (inference)."
)
HEAD = "| Game | Rank | Loading screen | Base game at rest | Base game | Game background (picture) | Reel background (picture) | Game background | Elements | Reel window |"
BOARD_HEADING = "### What the board games' backgrounds are (read)"
BOARD_INTRO = (
    "Each row shows the game as its art report does: the intro page (marked \"intro\"), the base game at rest (the"
    " screenshot the measures below were taken on) and the base game in play; then the game's own background and reel"
    " backing art files, as shipped, at small size (\"screen\" marks a cut from the at-rest screenshot)."
)
BOARD_HEAD = "| Game | Market | Loading screen | Base game at rest | Base game | Game background (picture) | Reel background (picture) | Game background | Elements | Reel window |"
MOVING = re.compile(r"turning|spinning|in.motion|blur", re.I)


def save(img, box, path):
    img = img.copy()
    img.thumbnail(box, Image.LANCZOS)
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGBA")
    img.save(path, "WEBP", quality=72, method=6)
    return {"file": path.name, "width": img.width, "height": img.height}


def pick_screens(screens, rest_file):
    """The loading screen, the at-rest screen and a base-game screen in play, from a run's game-screens index."""
    loading = next((s for s in screens if re.search(r"loading|preloader", s["file"] + " " + s.get("caption", ""), re.I) and s.get("stage") in ("intro", "loading")), None)
    label = "loading"
    if loading is None:
        loading = next((s for s in screens if s.get("stage") in ("intro", "loading")), None)
        label = "intro"
    rest = next((s for s in screens if s["file"].endswith(rest_file)), {"file": rest_file, "caption": "Base game at rest"})
    after = screens[screens.index(rest) + 1:] if rest in screens else screens
    ok = lambda s: s is not rest and (s.get("stage") or "").split(" ")[0] in ("base", "spin", "win", "main") and not re.search(r"panel|menu", s.get("caption", ""), re.I)
    inplay = [s for s in after if ok(s)] or [s for s in screens if ok(s)]
    play = next((s for s in inplay if not MOVING.search(s["file"] + " " + s.get("caption", ""))), inplay[0] if inplay else None)
    return (loading, label), rest, play


def cell(name, what, e):
    if e is None:
        return "not captured"
    alt = (e.get("caption") or what).replace("|", "/").replace("]", ")").replace("[", "(")[:160]
    return f"![{name}: {alt}](backgrounds/{e['file']})" + (f" {e['label']}" if e.get("label") else "")


def write_table(index, heading=HEADING, intro=INTRO, header=HEAD):
    s = DOC.read_text()
    start = s.index(heading)
    head = re.search(r"^\| Game \| [^|]+ \|.*\| Elements \| Reel window \|$", s[start:], re.M)
    if head is None:
        raise SystemExit(f"No table under {heading!r} in {DOC.name}.")
    t0 = start + head.start()
    end = s.find("\n\n", t0)
    end = len(s) if end < 0 else end
    rows = s[t0:end].split("\n")[2:]
    out = [heading, "", intro, "", header, "| " + " | ".join(["---"] * 10) + " |"]
    for row in rows:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        m = re.match(r"\[([^\]]+)\]\(#game-([^)]+)\)", cells[0])
        name, gid = m.groups()
        e = index[gid]
        pics = [
            cell(name, "loading screen", e["loading"]),
            cell(name, "base game at rest", e["rest"]),
            cell(name, "base game", e["play"]),
            " ".join(cell(name, "game background", x) for x in e["game"]),
            cell(name, "reel background", e["reels"]),
        ]
        out.append("| " + " | ".join(cells[:2] + pics + cells[-3:]) + " |")
    DOC.write_text(s[:start] + "\n".join(out) + s[end:])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--art", default=str(ROOT.parent / "Games-AI-art"))
    ap.add_argument("--only", default="", help="comma-separated game ids: remake only these games' pictures")
    args = ap.parse_args()
    art = Path(args.art)
    only = set(filter(None, args.only.split(",")))
    OUT.mkdir(exist_ok=True)
    data = json.loads(DATA.read_text())
    games = data["games"] + data.get("boardGames", [])
    index, notes = {}, []
    if only:
        unknown = only - {g["id"] for g in games}
        if unknown:
            raise SystemExit(f"Not in {DATA.name}: {', '.join(sorted(unknown))}")
        index = json.loads((OUT / "index.json").read_text())
    for old in OUT.glob("*.webp"):
        if not only or any(old.name.startswith(i + "-") and re.fullmatch(r"(loading|rest|play|game(-\d+)?|reels)", old.stem[len(i) + 1:]) for i in only):
            old.unlink()
    for g in games:
        if only and g["id"] not in only:
            continue
        run = art / "runs" / g["run"]
        m = g["measured"]
        files = m.get("artFiles") or {}
        shot_file = m["screenshot"]["file"]
        shot = Image.open(art / shot_file)
        screens = json.loads((run / "game-screens" / "index.json").read_text())["screens"]
        (loading, label), rest, play = pick_screens(screens, Path(shot_file).name)
        entry = {"loading": None, "rest": None, "play": None, "game": [], "reels": None}
        if loading:
            entry["loading"] = {**save(Image.open(run / loading["file"]), SCREEN_BOX, OUT / f"{g['id']}-loading.webp"), "source": loading["file"], "caption": loading.get("caption", ""), "label": "intro" if label == "intro" else None}
        else:
            notes.append(f"{g['id']}: no loading or intro screen in the run")
        entry["rest"] = {**save(shot, SCREEN_BOX, OUT / f"{g['id']}-rest.webp"), "source": shot_file, "caption": rest.get("caption", ""), "label": None}
        if play:
            entry["play"] = {**save(Image.open(run / play["file"]), SCREEN_BOX, OUT / f"{g['id']}-play.webp"), "source": play["file"], "caption": play.get("caption", ""), "label": None}
        for n, b in enumerate(files.get("baseBackground") or [], 1):
            src = run / "components" / (b["component"] + ".png")
            if not src.exists():
                notes.append(f"{g['id']}: {src.relative_to(art)} missing, screen used")
                continue
            if b.get("width") and b.get("height") and b["width"] < b["height"]:
                notes.append(f"{g['id']}: {b['component']} is a strip ({b['width']}x{b['height']}), screen used")
                continue
            name = f"{g['id']}-game{'' if n == 1 else f'-{n}'}.webp"
            entry["game"].append({**save(Image.open(src), GAME_BOX, OUT / name), "source": b["component"], "caption": "game background, art file", "label": "art file"})
        if not entry["game"]:
            entry["game"] = [{**save(shot, GAME_BOX, OUT / f"{g['id']}-game.webp"), "source": shot_file, "caption": "game background, from the screen", "label": "screen"}]
        reel = files.get("reelBacking")
        src = run / "components" / (reel["component"] + ".png") if reel else None
        if src is not None and src.exists():
            entry["reels"] = {**save(Image.open(src), REEL_BOX, OUT / f"{g['id']}-reels.webp"), "source": reel["component"], "caption": "reel background, art file", "label": "art file"}
        else:
            if src is not None:
                notes.append(f"{g['id']}: {src.relative_to(art)} missing, screen used")
            x0, y0, x1, y1 = m["boxes"]["reelGrid"]
            sx, sy = shot.width / m["screenshot"]["width"], shot.height / m["screenshot"]["height"]
            crop = shot.crop((round(x0 * sx), round(y0 * sy), round(x1 * sx), round(y1 * sy)))
            entry["reels"] = {**save(crop, REEL_BOX, OUT / f"{g['id']}-reels.webp"), "source": shot_file, "caption": "reel grid, from the screen", "label": "screen"}
        index[g["id"]] = entry
    (OUT / "index.json").write_text(json.dumps(index, indent=1) + "\n")
    write_table(index)
    if BOARD_HEADING in DOC.read_text():
        write_table(index, BOARD_HEADING, BOARD_INTRO, BOARD_HEAD)
    size = sum(p.stat().st_size for p in OUT.glob("*.webp"))
    print(f"{len(index)} games, {len(list(OUT.glob('*.webp')))} pictures, {size / 1024:.0f} KB in documents/backgrounds/; table rewritten.")
    for n in notes:
        print(n)


if __name__ == "__main__":
    main()
