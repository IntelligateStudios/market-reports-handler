#!/usr/bin/env python3
"""The list's colours measured three more times: the background only, the reels only, the bonus round only.

    python3 -I tools/excel_list_colour_parts.py

Reads:  boards/2026-12-01-excel-list-games/board.json, registry/games.json (each game's Theo Win Index, as stated),
        documents/excel-list-games/<key>.webp (the 640 px copy of each main screen),
        documents/excel-list-games/regions.json (each screen's reel window and what is neither reels nor
        background, marked by eye), documents/excel-list-games/bonus/<key>.webp and bonus.json (one bonus-round
        frame per game we captured, with its source).
Writes: documents/excel-list-games.json `colourParts` (background, reels, bonus: families and per game, in the
        shape of `colours`) and documents/excel-list-games/colour-parts-how.webp (three screens with the parts
        drawn on them). Then run tools/excel_list_games.py and tools/build_site.py.
Every pixel is sorted exactly as in `colours`: hue bands red to magenta, black under 0.12 lightness, grey and
white under 0.12 saturation; a family's share is its part of all measured pixels of all games.
"""
import json
import re
import statistics as st
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "documents" / "excel-list-games"
DATA = ROOT / "documents" / "excel-list-games.json"
FAM = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "magenta"]
EDGES = [15, 45, 70, 160, 200, 255, 290, 335]  # degrees; above 335 wraps to red
ALL = FAM + ["black", "grey", "white"]
PAD = 0.02  # the reel frame: this part of the width around a reel window is neither reels nor background
MIN_BG = 0.05  # a background that covers less of the screen is not measured


def classify(a):
    mx, mn = np.max(a, 1) / 255, np.min(a, 1) / 255
    l, d = (mx + mn) / 2, mx - mn
    with np.errstate(divide="ignore", invalid="ignore"):
        s = np.where(d == 0, 0, d / np.where(l > 0.5, 2 - mx - mn, mx + mn + 1e-9))
    hsv = np.asarray(Image.fromarray(a.reshape(1, -1, 3).astype("uint8")).convert("HSV")).reshape(-1, 3)
    idx = np.searchsorted(EDGES, hsv[:, 0].astype(float) * 360 / 255, side="left")
    lab = np.array(FAM + ["red"])[np.minimum(np.where(idx >= 8, 0, idx), 8)]
    lab = np.where(s < 0.12, np.where(l > 0.85, "white", "grey"), lab)
    return np.where(l < 0.12, "black", lab)


def masks(shape, reg):
    h, w = shape
    reels, taken = np.zeros((h, w), bool), np.zeros((h, w), bool)
    pad = round(PAD * w)
    for x0, y0, x1, y1 in reg.get("reels", []):
        X0, Y0, X1, Y1 = round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)
        reels[Y0:Y1, X0:X1] = True
        taken[max(0, Y0 - pad):Y1 + pad, max(0, X0 - pad):X1 + pad] = True
    for x0, y0, x1, y1 in reg.get("skip", []):
        taken[round(y0 * h):round(y1 * h), round(x0 * w):round(x1 * w)] = True
    return reels, ~taken


def table(rows, theo):
    """rows: [(entry, pixels N x 3, share of its screen)] -> the `colours` shape."""
    tot, colsum, n, per = {k: 0 for k in ALL}, {k: np.zeros(3) for k in ALL}, 0, []
    for e, a, part in rows:
        lab = classify(a)
        sh = {k: float(np.mean(lab == k)) for k in ALL}
        for k in ALL:
            m = lab == k
            tot[k] += int(m.sum())
            colsum[k] += a[m].sum(0)
        n += len(a)
        chrom = {k: sh[k] for k in FAM}
        per.append({"row": e["row"], "key": e["key"], "game": e["game"], "shares": {k: round(v, 4) for k, v in sh.items()},
                    "dominant": max(chrom, key=chrom.get), "ofScreen": round(part, 3), "theo": theo.get(e["key"])})
    ranked = sorted([p for p in per if p["theo"]], key=lambda p: -p["theo"])
    third = len(ranked) // 3
    fams = []
    for k in ALL:
        mean = colsum[k] / max(tot[k], 1)
        f = {"family": k, "share": round(tot[k] / n, 4), "dominantIn": sum(p["dominant"] == k for p in per),
             "atLeast10": sum(p["shares"][k] >= 0.10 for p in per), "meanColour": "#%02x%02x%02x" % tuple(int(round(v)) for v in mean)}
        if third >= 5:
            f["shareTopThird"] = round(st.mean(p["shares"][k] for p in ranked[:third]), 4)
            f["shareBottomThird"] = round(st.mean(p["shares"][k] for p in ranked[-third:]), 4)
        fams.append(f)
    return {"games": len(per), "families": fams, "perGame": per, "theoGames": len(ranked), "thirdSize": third}


def main():
    board = json.loads((ROOT / "boards" / "2026-12-01-excel-list-games" / "board.json").read_text())["games"]
    ledger = {g["id"]: g for g in json.loads((ROOT / "registry" / "games.json").read_text())["games"]}
    regions = json.loads((OUT / "regions.json").read_text())["games"]
    bonus = {b["key"]: b for b in json.loads((OUT / "bonus" / "bonus.json").read_text())}
    theo, entries = {}, {}
    for e in board:
        g = ledger.get(e.get("id")) or {}
        v = [float(m.group(1)) for a in g.get("appearances", []) if a.get("value") for m in [re.search(r"([\d.]+)x", a["value"])] if m]
        theo[e["key"]] = max(v) if v else None
        entries.setdefault(e["key"], {"row": e["row"], "key": e["key"], "game": g.get("name", e["game"])})
    bg, reels, bon, left = [], [], [], {"background": [], "reels": []}
    for key, reg in regions.items():
        e = entries[key]
        if reg.get("duplicate") or reg.get("bonus"):
            continue
        a = np.asarray(Image.open(OUT / f"{key}.webp").convert("RGB")).astype(int)
        rm, bm = masks(a.shape[:2], reg)
        reels.append((dict(e, note="a photo of a cabinet" if reg.get("photo") else ""), a[rm], rm.mean()))
        if reg.get("nobg"):
            left["background"].append({"row": e["row"], "game": e["game"], "why": reg["nobg"]})
        elif bm.mean() < MIN_BG:
            left["background"].append({"row": e["row"], "game": e["game"], "why": "under %d%% of the screen is background" % (MIN_BG * 100)})
        else:
            bg.append((e, a[bm], bm.mean()))
    for key, b in bonus.items():
        a = np.asarray(Image.open(OUT / "bonus" / f"{key}.webp").convert("RGB")).astype(int)
        bon.append((dict(entries[key], source=b["source"], frame=b["frame"], shows=b["shows"]), a.reshape(-1, 3), 1.0))
    parts = {}
    for name, rows in (("background", bg), ("reels", reels), ("bonus", bon)):
        t = table(rows, theo)
        extra = {r[0]["key"]: r[0] for r in rows}
        for p in t["perGame"]:
            for f in ("note", "source", "frame", "shows"):
                if extra[p["key"]].get(f):
                    p[f] = extra[p["key"]][f]
        t["leftOut"] = left.get(name, [])
        parts[name] = t
    data = json.loads(DATA.read_text())
    data["colourParts"] = parts
    DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    # how the parts were cut: three screens, reels outlined, background left clear, the rest dimmed
    cells = []
    for key in ("igt-cash-eruption", "playson-king-of-the-sky", "pragmatic-gates-of-olympus"):
        im = Image.open(OUT / f"{key}.webp").convert("RGB")
        a = np.asarray(im).astype(float)
        rm, bm = masks(a.shape[:2], regions[key])
        a[~bm & ~rm] = a[~bm & ~rm] * 0.3
        a[rm] = a[rm] * 0.6 + np.array([0, 90, 0])
        c = Image.fromarray(a.clip(0, 255).astype("uint8"))
        d = ImageDraw.Draw(c)
        for x0, y0, x1, y1 in regions[key]["reels"]:
            d.rectangle([x0 * c.width, y0 * c.height, x1 * c.width, y1 * c.height], outline=(60, 255, 60), width=3)
        cells.append(c.resize((480, round(c.height * 480 / c.width))))
    sheet = Image.new("RGB", (len(cells) * 484 - 4, max(c.height for c in cells)), (255, 255, 255))
    for i, c in enumerate(cells):
        sheet.paste(c, (i * 484, 0))
    sheet.save(OUT / "colour-parts-how.webp", "WEBP", quality=78, method=6)
    for name, t in parts.items():
        print(name, t["games"], "games, left out", len(t["leftOut"]), "| theo", t["theoGames"], "third", t["thirdSize"])
        for f in sorted(t["families"], key=lambda x: -x["share"]):
            print("  %-8s %5.1f%%  dom %2d  10%%+ %2d  %s  top %s  bottom %s" % (f["family"], f["share"] * 100, f["dominantIn"], f["atLeast10"], f["meanColour"],
                  "%.1f" % (f["shareTopThird"] * 100) if "shareTopThird" in f else "-", "%.1f" % (f["shareBottomThird"] * 100) if "shareBottomThird" in f else "-"))


if __name__ == "__main__":
    main()
