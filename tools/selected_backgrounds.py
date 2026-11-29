#!/usr/bin/env python3
"""The "Selected backgrounds" page: the games Roei picked, each with its screens and background pictures.

    python3 -I tools/selected_backgrounds.py [--art ../Games-AI-art] [--slotcatalog-html <saved page>]

Reads:  documents/selected-backgrounds.json (the games as asked, each with its ledger id, art files to use where the
        background study has none, and its SlotCatalog row); registry/games.json (name, provider, art status and
        report); documents/background-data.json and documents/backgrounds/index.json (the pictures the Backgrounds
        table already has); in Games-AI-art each analysed run's game-screens/index.json, screens and
        components/<component>.png. With --slotcatalog-html, the saved HTML of the page another session made of
        SlotCatalog's screenshots (rows numbered as in the JSON), whose pictures it takes once.
Writes: documents/selected-backgrounds/<game id>-{loading,rest,play,game,reels}.webp for analysed games not in the
        background study; documents/selected-backgrounds/slotcatalog/row-<n>.webp (640 px wide) and its thumbnail;
        documents/selected-backgrounds.md, the page build_site.py shows.
"""
import argparse
import base64
import html
import io
import json
import re
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import background_thumbs as B  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "documents"
SPEC = DOCS / "selected-backgrounds.json"
OUT = DOCS / "selected-backgrounds"
SC = OUT / "slotcatalog"
PAGE = DOCS / "selected-backgrounds.md"


def take_slotcatalog(page):
    """Save each row's SlotCatalog screenshot from the other session's page, 640 px wide."""
    SC.mkdir(parents=True, exist_ok=True)
    s = Path(page).read_text()
    for n, row in re.findall(r'<tr><td class="num">(\d+)</td>(.*?)</tr>', s, re.S):
        m = re.search(r'src="data:image/\w+;base64,([^"]+)"', row)
        if not m:
            continue
        img = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert("RGB")
        if img.width > 640:
            img = img.resize((640, round(img.height * 640 / img.width)), Image.LANCZOS)
        img.save(SC / f"row-{n}.webp", "WEBP", quality=78, method=6)


def rest_screen(screens):
    for s in screens:
        if s.get("stage") == "main" and (s.get("caption", "").startswith("Base game at rest") or "at-rest" in s["file"]):
            return s["file"]
    return next((s["file"] for s in screens if s.get("stage") == "main"), screens[0]["file"])


def pictures(g, game, art, index):
    """The five pictures of an analysed game: from the background study where it has them, else made here."""
    if g["id"] in index:
        e = index[g["id"]]
        fix = lambda x: x and {**x, "file": "backgrounds/" + x["file"]}
        return {k: (fix(e[k]) if k != "game" else [fix(x) for x in e[k]]) for k in ("loading", "rest", "play", "game", "reels")}
    run = art / "runs" / game["analysis"]["art"]["run"]
    screens = json.loads((run / "game-screens" / "index.json").read_text())["screens"]
    rest_file = rest_screen(screens)
    (loading, label), rest, play = B.pick_screens(screens, Path(rest_file).name)
    OUT.mkdir(exist_ok=True)
    out = {}
    for key, s, lab in (("loading", loading, "intro" if label == "intro" else None), ("rest", rest, None), ("play", play, None)):
        if s is None:
            out[key] = None
            continue
        f = OUT / f"{g['id']}-{key}.webp"
        out[key] = {**B.save(Image.open(run / s["file"]), B.SCREEN_BOX, f), "caption": s.get("caption", ""), "label": lab}
        out[key]["file"] = "selected-backgrounds/" + f.name
    for key, box in (("game", B.GAME_BOX), ("reels", B.REEL_BOX)):
        comp = g["art"][key]
        f = OUT / f"{g['id']}-{key}.webp"
        e = {**B.save(Image.open(run / "components" / (comp + ".png")), box, f), "caption": f"{'game' if key == 'game' else 'reel'} background, art file", "label": "art file"}
        e["file"] = "selected-backgrounds/" + f.name
        out[key] = [e] if key == "game" else e
    return out


def cell(name, what, e):
    if e is None:
        return "not captured"
    alt = (e.get("caption") or what).replace("|", "/").replace("]", ")").replace("[", "(")[:160]
    return f"![{name}: {alt}]({e['file']})" + (f" {e['label']}" if e.get("label") else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--art", default=str(ROOT.parent / "Games-AI-art"))
    ap.add_argument("--slotcatalog-html")
    a = ap.parse_args()
    art = Path(a.art)
    if a.slotcatalog_html:
        take_slotcatalog(a.slotcatalog_html)
    spec = json.loads(SPEC.read_text())
    games = {g["id"]: g for g in json.loads((ROOT / "registry" / "games.json").read_text())["games"]}
    index = json.loads((DOCS / "backgrounds" / "index.json").read_text())
    rows = []
    for g in spec["games"]:
        game = games.get(g["id"]) if g["id"] else None
        name = game["name"] if game else g["name"]
        provider = game["provider"] if game else g["provider"]
        status = ((game or {}).get("analysis") or {}).get("art", {}).get("status", "none")
        title = f"[{name}](#game-{g['id']})" if game else name
        if status == "complete":
            report = game["analysis"]["art"]["report"]
            ours = f"analysed, [art report]({report})"
            p = pictures(g, game, art, index)
            pics = [cell(name, "loading screen", p["loading"]), cell(name, "base game at rest", p["rest"]), cell(name, "base game", p["play"]),
                    " ".join(cell(name, "game background", x) for x in p["game"]), cell(name, "reel background", p["reels"])]
        else:
            ours = {"blocked": "blocked, no art run (reason on its game page)", "none": "not analysed"}.get(status, status)
            if g.get("note"):
                ours += ". " + g["note"]
            pics = ["–"] * 5
        sc = g.get("slotcatalog")
        if sc and (SC / f"row-{sc['row']}.webp").exists():
            thumb = OUT / "slotcatalog" / f"row-{sc['row']}-thumb.webp"
            B.save(Image.open(SC / f"row-{sc['row']}.webp"), B.SCREEN_BOX, thumb)
            label = f"[{sc['as']}]({sc['url']})" + (f", {sc['other']}" if sc.get("other") else "")
            scc = f"![SlotCatalog screenshot of {sc['as']}](selected-backgrounds/slotcatalog/{thumb.name}) {label}"
        else:
            scc = g.get("slotcatalogNote") or "–"
        rows.append(f"| {g['asked']} | {title} | {provider} | {ours} | " + " | ".join(pics) + f" | {scc} |")
    page = [
        "The games Roei selected for a closer look at their backgrounds (29 Nov 2026), in his order and with the names he gave; the second column is the game each name was matched to, as he confirmed. For each analysed game: the loading screen (or the intro page, marked \"intro\"), the base game at rest and in play, from its art report's real screens, then its background and reel background art files as shipped (\"screen\" marks a cut from the screen where the game ships no single picture). The last column is the base-game screenshot on SlotCatalog, watermarked, as another session collected it; it is the only picture of the blocked games, whose demos refuse visitors from the United States or did not open.",
        "",
        "| Asked as | Game | Provider | Our art | Loading screen | Base game at rest | Base game | Game background | Reel background | SlotCatalog |",
        "| " + " | ".join(["---"] * 10) + " |",
        *rows,
        "",
        "Matches and choices are recorded in `records/2026-11-29-selected-backgrounds.md`. SlotCatalog's Money Stacks is Pragmatic Play's, a different game from the report's AGS Money Stacks, so it is left out; its 12 Masks of Fire Drums is shown because SlotCatalog does not list Drum Frenzy, and is labelled as the other game.",
    ]
    PAGE.write_text("\n".join(page) + "\n")
    print(f"{PAGE.relative_to(ROOT)}: {len(rows)} games.")


if __name__ == "__main__":
    main()
