#!/usr/bin/env python3
"""The "Excel list games" page: every game of the Excel list of top performers, its main screen and its background.

    python3 -I tools/excel_list_games.py [--shots <folder of original screenshots>]

Reads:  boards/2026-12-01-excel-list-games/board.json (the list in the file's order: row, game, provider, and for each
        its main-screen screenshot: where it came from, `screen`); documents/excel-list-games.json (each game's
        reading of its screenshot, `read`, written by whoever looked at it, the recommendations, `proposals`, the reading
        of the games' report performance, `performance`, five further sets of ten drawn backgrounds, `extraSets`, three background families, `families`, three original packages by colour popularity, `packs`, three original themes on the leaders' look and feel, `themes`, the colour families measured over the list, `colours`, the same count on the background, the reels and the bonus, `colourParts` (written by tools/excel_list_colour_parts.py), and the second round of themes, `themes2`);
        registry/games.json (ledger id, provider and art status of each game).
        With --shots, the original screenshots named in board.json (`screen.original`), from that folder.
Writes: with --shots, documents/excel-list-games/<key>.webp (the screenshot at 640 px wide, the copy the page shows
        and the measures are taken on) and <key>-thumb.webp (240 px wide); always, the `measured` part of each game
        in documents/excel-list-games.json (from the 640 px copy) and documents/excel-list-games.md, the page
        build_site.py shows.

Measured on the whole screenshot and on its edge band (the outer eighth of each side, where the game background
shows around the reels on most screens), with the definitions of tools/measure.py in Games-AI-art: brightness is the
mean luma, contrast the spread between the 5th and 95th luma percentiles, saturation the mean HSV saturation.
"""
import argparse
import colorsys
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BOARD = ROOT / "boards" / "2026-12-01-excel-list-games" / "board.json"
DATA = ROOT / "documents" / "excel-list-games.json"
OUT = ROOT / "documents" / "excel-list-games"
PAGE = ROOT / "documents" / "excel-list-games.md"
LEDGER = ROOT / "registry" / "games.json"
WIDE, THUMB = 640, 240
HUES = [(15, "red"), (45, "orange"), (70, "yellow"), (160, "green"), (200, "cyan"), (255, "blue"), (290, "purple"), (335, "magenta"), (360, "red")]


def hue_name(rgb):
    r, g, b = [v / 255 for v in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if l < 0.12:
        return "black"
    if s < 0.12:
        return "white" if l > 0.85 else "grey"
    for lim, n in HUES:
        if h * 360 <= lim:
            return n
    return "red"


def stats(p):
    lum = (0.2126 * p[:, 0] + 0.7152 * p[:, 1] + 0.0722 * p[:, 2]) / 255
    mx, mn = p.max(1) / 255, p.min(1) / 255
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-9), 0)
    o = np.sort(lum)
    m = p.mean(0)
    return {
        "brightness": round(float(lum.mean()), 3),
        "contrast": round(float(o[int(0.95 * (len(o) - 1))] - o[int(0.05 * (len(o) - 1))]), 3),
        "saturation": round(float(sat.mean()), 3),
        "meanColour": "#%02x%02x%02x" % tuple(int(round(v)) for v in m),
        "meanHue": hue_name(m),
    }


def measure(path):
    a = np.asarray(Image.open(path).convert("RGB"), dtype=np.float64)
    h, w = a.shape[:2]
    by, bx = max(1, h // 8), max(1, w // 8)
    mask = np.zeros((h, w), bool)
    mask[:by], mask[-by:], mask[:, :bx], mask[:, -bx:] = True, True, True, True
    return {"width": w, "height": h, "screen": stats(a.reshape(-1, 3)), "edgeBand": stats(a[mask])}


def save(img, width, path):
    img = img.convert("RGB")
    if img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    img.save(path, "WEBP", quality=74, method=6)


def esc_cell(text):
    return str(text or "").replace("|", "/").replace("\n", " ")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots")
    args = ap.parse_args()
    board = json.loads(BOARD.read_text())
    data = json.loads(DATA.read_text()) if DATA.exists() else {"games": {}, "proposals": []}
    ledger = {g["id"]: g for g in json.loads(LEDGER.read_text())["games"]}
    OUT.mkdir(parents=True, exist_ok=True)
    for e in board["games"]:
        sc = e.get("screen") or {}
        key = e["key"]
        if args.shots and sc.get("original"):
            img = Image.open(Path(args.shots) / sc["original"])
            save(img, WIDE, OUT / f"{key}.webp")
            save(img, THUMB, OUT / f"{key}-thumb.webp")
        if (OUT / f"{key}.webp").exists():
            data["games"].setdefault(key, {})["measured"] = measure(OUT / f"{key}.webp")
    DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")

    f2 = lambda v: "%.2f" % v
    md = [
        board["about"],
        "",
        "## What the backgrounds are (read)",
        "",
        "Each row shows the game's main screen, the base game. **Our frame** is a real screenshot from the game's art run in"
        " Games AI art or its capture in Intelligate HQ; **web** is a public screenshot, named with the page it came from"
        " (Sources, below). Game background, Elements and Reel window are read from that one screenshot, as on the"
        " Backgrounds page; Mood and colours is read too. Where no screenshot of the game's base game was found, the row"
        " says so and nothing is read.",
        "",
        "| Row | Game | Provider | Art analysis | Main screen | Game background | Elements | Reel window | Mood and colours |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for e in board["games"]:
        key, sc = e["key"], e.get("screen") or {}
        g = ledger.get(e.get("id") or "")
        name = g["name"] if g else e["game"]
        link = f"[{esc_cell(name)}](#game-{g['id']})" if g else esc_cell(name)
        status = g["analysis"]["art"]["status"] if g else "not in ledger"
        r = data["games"].get(key, {}).get("read") or {}
        pic = f"![{esc_cell(name)}: {esc_cell(sc.get('shows', 'main screen'))[:140]}](excel-list-games/{key}-thumb.webp) {sc.get('kind', '')}" if (OUT / f"{key}-thumb.webp").exists() else "no screenshot found"
        md.append(
            f"| {e['row']} | {link} | {esc_cell(g['provider'] if g and g['provider'] else e.get('provider'))} | {status} | {pic} | "
            f"{esc_cell(r.get('background', ''))} | {r.get('elements', '') if r else ''} | {esc_cell(r.get('reelWindow', ''))} | {esc_cell(r.get('mood', ''))} |"
        )
    md += [
        "",
        "## Main screens (measured)",
        "",
        "Measured from pixels on the 640 px copy of each screenshot: the whole screen, and its edge band (the outer eighth of"
        " each side, mostly game background around the reels). Brightness and saturation run 0 to 1; contrast is the spread"
        " between the 5th and 95th brightness percentiles. Web screenshots are compressed and may be resized or cropped by"
        " their site, so these figures compare roughly, not exactly, with the Backgrounds page's.",
        "",
        "| Row | Game | Screen brightness | Screen contrast | Screen saturation | Edge brightness | Edge saturation | Edge mean colour |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for e in board["games"]:
        m = data["games"].get(e["key"], {}).get("measured")
        if not m:
            continue
        s, b = m["screen"], m["edgeBand"]
        md.append(f"| {e['row']} | {esc_cell(e['game'])} | {f2(s['brightness'])} | {f2(s['contrast'])} | {f2(s['saturation'])} | {f2(b['brightness'])} | {f2(b['saturation'])} | {b['meanColour']} ({b['meanHue']}) |")
    if data.get("summary"):
        md += ["", "## What the list shows (read and measured)", ""] + data["summary"]
    if data.get("performance"):
        md += ["", "## How the games perform, and what their backgrounds share", ""] + data["performance"]
    if data.get("proposals"):
        md += ["", "## Ten proposed backgrounds", "", data.get("proposalsIntro", ""), ""]
        for i, p in enumerate(data["proposals"], 1):
            md += [f"### {i}. {p['title']}", ""]
            if p.get("picture") and (ROOT / "documents" / p["picture"]).exists():
                md += [f"![{esc_cell(p['title'])}, generated]({p['picture']})", ""]
            md += [p["why"], "", f"**Background:** {p['background']}", "", f"**Reel window:** {p['reelWindow']}", "", f"**Targets:** {p['targets']}", "", f"**Rests on:** {p['restsOn']}", ""]
            if p.get("prompt"):
                md += [f"**Generation prompt:** {p['prompt']}", ""]
            md += [f"**Picture:** {p.get('pictureNote', 'not generated yet')}", ""]
    if data.get("families"):
        fam = data["families"]
        heads = [c["label"] for c in fam["rows"][0]["cells"]]
        md += ["", "## Background families: three options with all their backgrounds", "", fam["intro"], "",
               "| Option | " + " | ".join(heads) + " |", "| --- |" + " --- |" * len(heads)]
        for r in fam["rows"]:
            cells = []
            for c in r["cells"]:
                m = c["measured"]["screen"]
                pic = f"![{esc_cell(r['title'])}: {esc_cell(c['label'])}, generated]({c['thumb']})" if (ROOT / "documents" / c["thumb"]).exists() else "not drawn"
                cells.append(f"{pic} {m['brightness']:.2f} / {m['saturation']:.2f}" + (" (redrawn)" if c.get("redrawn") else ""))
            md.append(f"| **{esc_cell(r['title'])}** | " + " | ".join(cells) + " |")
    if data.get("colours"):
        co = data["colours"]
        pct = lambda v: f"{v * 100:.1f}%"
        md += ["", "## Colours in numbers (measured)", "",
               f"Every pixel of the {co['games']} screenshots (the 640 px copies; whole screens, interface included) sorted into a colour family by hue, with black (lightness under 0.12) and grey or white (saturation under 0.12) apart. "
               "**Share** is the family's part of all pixels; **dominant in** counts the games where it is the largest colour family (black, grey and white not counted); **10% or more** counts the games where it covers at least a tenth of the screen; the swatch is the family's mean colour. "
               f"The last two columns compare the {co['thirdSize']} games with the highest Theo Win Index with the {co['thirdSize']} with the lowest ({co['theoGames']} games have a Theo figure).", "",
               "| Colour | Share of all pixels | Dominant in (games) | 10% or more (games) | Mean colour | Top third by Theo | Bottom third |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for f in sorted(co["families"], key=lambda x: -x["share"]):
            md.append(f"| {f['family']} | {pct(f['share'])} | {f['dominantIn']} | {f['atLeast10']} | {f['meanColour']} | {pct(f['shareTopThird'])} | {pct(f['shareBottomThird'])} |")
        md += ["", "Each game's three largest colour families (measured, share of its screen):", "", "| Row | Game | 1st | 2nd | 3rd | Dominant colour |", "| --- | --- | --- | --- | --- | --- |"]
        for g in sorted(co["perGame"], key=lambda x: x["row"]):
            top3 = sorted(g["shares"].items(), key=lambda kv: -kv[1])[:3]
            md.append(f"| {g['row']} | {esc_cell(g['game'])} | " + " | ".join(f"{k} {pct(v)}" for k, v in top3) + f" | {g['dominant']} |")
    if data.get("colourParts") and data.get("colours"):
        cp, co = data["colourParts"], data["colours"]
        pct = lambda v: f"{v * 100:.1f}%"
        bgp, rlp, bnp = cp["background"], cp["reels"], cp["bonus"]
        whole = {f["family"]: f for f in co["families"]}
        part = {n: {f["family"]: f for f in cp[n]["families"]} for n in cp}
        md += ["", "## Colours three more times: the background, the reels, the bonus (measured)", "",
               "Roei: \"Now let's do the colors analysis 3 more times. One table only the background of the game. One only on the reels. One only on the bonus.\" "
               "The same count as \"Colours in numbers\" (same hue bands, same black, grey and white), on a part of each screen instead of the whole of it. "
               "On every main screen the reel window was marked by eye, and so was everything that is neither reels nor background: interface, logo, prize meters, and the collectors and feature panels fixed to the reel frame. "
               f"**Reels** is the reel window, symbols included. **Background** is what is left: the scene, with the characters and props that stand beside the reels; a band of {int(0.02 * 100)}% of the width round the reel window (its frame) counts as neither. "
               "**Bonus** is one whole frame of the bonus round, interface included, so it compares with the whole-screen table. "
               "Below, three of the screens with the parts drawn on them: reels outlined in green, background at full colour, the rest dimmed.", "",
               "![Three main screens with the reels outlined, the background left clear and the rest dimmed](excel-list-games/colour-parts-how.webp)", "",
               "### The four counts side by side", "",
               f"Share of all measured pixels. Whole screen: {co['games']} games. Background: {bgp['games']}. Reels: {rlp['games']}. Bonus: {bnp['games']}. Each row's largest figure is in bold.", "",
               "| Colour | Whole screen | Background only | Reels only | Bonus only |", "| --- | --- | --- | --- | --- |"]
        for f in sorted(co["families"], key=lambda x: -x["share"]):
            k = f["family"]
            vals = [whole[k]["share"], part["background"][k]["share"], part["reels"][k]["share"], part["bonus"][k]["share"]]
            md.append(f"| {k} | " + " | ".join(f"**{pct(v)}**" if v == max(vals) else pct(v) for v in vals) + " |")

        def fam_table(t, thirds):
            head = "| Colour | Share of measured pixels | Dominant in (games) | 10% or more (games) | Mean colour |" + (" Top third by Theo | Bottom third |" if thirds else "")
            out = [head, "| --- | --- | --- | --- | --- |" + (" --- | --- |" if thirds else "")]
            for f in sorted(t["families"], key=lambda x: -x["share"]):
                out.append(f"| {f['family']} | {pct(f['share'])} | {f['dominantIn']} | {f['atLeast10']} | {f['meanColour']} |" + (f" {pct(f['shareTopThird'])} | {pct(f['shareBottomThird'])} |" if thirds else ""))
            return out

        def game_table(t, last, cell):
            out = ["| Row | Game | 1st | 2nd | 3rd | Dominant colour | " + last + " |", "| --- | --- | --- | --- | --- | --- | --- |"]
            for g in sorted(t["perGame"], key=lambda x: x["row"]):
                top3 = sorted(g["shares"].items(), key=lambda kv: -kv[1])[:3]
                out.append(f"| {g['row']} | {esc_cell(g['game'])} | " + " | ".join(f"{k} {pct(v)}" for k, v in top3) + f" | {g['dominant']} | {cell(g)} |")
            return out

        md += ["", "### Background only", "",
               f"{bgp['games']} games. A family's share is its part of all background pixels of all games, so a game whose background fills more of the screen counts for more. "
               f"The last two columns compare the {bgp['thirdSize']} games with the highest Theo Win Index with the {bgp['thirdSize']} with the lowest ({bgp['theoGames']} of these games have a Theo figure).", ""]
        md += fam_table(bgp, True)
        md += ["", "Left out, because the screenshot shows no background to measure: " + "; ".join(f"{esc_cell(x['game'])} ({x['why']})" for x in sorted(bgp["leftOut"], key=lambda x: x["row"])) + ". The three screenshots that show a bonus round are in the bonus table.", "",
               "Each game's three largest colour families in its background (measured), and how much of the screen the measured background is:", ""]
        md += game_table(bgp, "Background, share of screen", lambda g: pct(g["ofScreen"]))
        md += ["", "### Reels only", "",
               f"{rlp['games']} games: the reel window with the symbols that happened to be on it in the screenshot. "
               f"Top and bottom third by Theo: {rlp['thirdSize']} games each ({rlp['theoGames']} with a Theo figure).", ""]
        md += fam_table(rlp, True)
        md += ["", "Each game's three largest colour families on its reels (measured):", ""]
        md += game_table(rlp, "Note", lambda g: g.get("note", ""))
        own = sum(1 for g in bnp["perGame"] if "list screenshot" not in g.get("source", ""))
        md += ["", "### Bonus only", "",
               f"{bnp['games']} games: one frame of the bonus round each. {own} are our own captures (Games AI art runs and the Intelligate HQ competitor captures); {bnp['games'] - own} are list screenshots that show a bonus round instead of the base game. "
               "The other games of the list have no bonus frame: the public pages gave one base-game picture each, and seven analysed games were captured without a bonus round. "
               f"Too few games carry a Theo figure ({bnp['theoGames']}) to compare thirds.", ""]
        md += fam_table(bnp, False)
        main = {p["key"]: p for p in co["perGame"]}
        both = [g for g in bnp["perGame"] if g["key"] in main and "list screenshot" not in g.get("source", "")]
        if both:
            md += ["", f"The same {len(both)} games, main screen against bonus frame (mean of each game's share, whole screens; measured):", "",
                   "| Colour | Main screen | Bonus | Change |", "| --- | --- | --- | --- |"]
            rows = []
            for k in [f["family"] for f in co["families"]]:
                a = sum(main[g["key"]]["shares"][k] for g in both) / len(both)
                b = sum(g["shares"][k] for g in both) / len(both)
                rows.append((k, a, b))
            for k, a, b in sorted(rows, key=lambda r: -r[2]):
                md.append(f"| {k} | {pct(a)} | {pct(b)} | {(b - a) * 100:+.1f} points |")
        md += ["", "Each bonus frame, its three largest colour families (measured) and where the frame comes from:", ""]
        md += game_table(bnp, "Frame", lambda g: esc_cell(f"{g.get('shows', '')} ({g.get('source', '')}, {g.get('frame', '')})"))
    if data.get("themes2"):
        t2 = data["themes2"]
        md += ["", "## Our themes on the leaders, second round: prompt only against prompt plus the leader's screen", "",
               f"Roei: \"do it again and better, with same level of complexity of the image (if the base is simple, so should our). Make 2 attempts for generating each image\". Backgrounds and reels only, drawn with {t2['model']}, the newest Nano Banana the project lists. "
               "**A** is the prompt alone. **B** is the prompt plus the leader's base-game screenshot attached as a reference, the prompt saying what to take from it (level of detail, brightness, saturation, rendering) and what not (everything it depicts); reels B also had our own background B attached. "
               "**Complexity** is edge density: the share of pixels with a strong brightness step, measured on the same interface-free background patches of the leader's screen and of ours; matched means within 0.10 of the leader. "
               "Tone is the edge band's brightness and saturation; kept means within 0.05 and 0.10 of the leader's. Distance is the colour-histogram distance to the leader (0.16 is the list's median between two different games). Every picture was also compared with the leader by eye.", "",
               "What the two ways did (read and measured): attaching the leader's screen pulled the picture towards the leader's rendering and palette (smaller distance in all three rows), and with it the leader's own content. For Fire Rail Express the model copied the leader's locomotive drawings in three attempts out of four (once with its torn postcards and the word POSTCARD), which were rejected; the service itself refused two reel pictures as too close to an attached image. The prompt alone never copied anything, and matched the leader's complexity in two rows of three.", "",
               "| Leader | Our theme | Background A: prompt only | Background B: prompt + leader's screen | Reels A: prompt only | Reels B: prompt + leader's screen |", "| --- | --- | --- | --- | --- | --- |"]
        kept = lambda b: "kept" if b else "missed"
        for r in t2["rows"]:
            row = [f"![{esc_cell(r['leaderName'])}: main screen]({r['leaderThumb']}) {esc_cell(r['leaderName'])}. Complexity {r['leaderComplexity']:.2f}; reels {r['grid']}.", f"**{esc_cell(r['title'])}**"]
            for c in r["cells"]:
                ck = c["checks"]
                pic = f"![{esc_cell(r['title'])}: {esc_cell(c['label'])}, generated]({c['thumb']})"
                if c["col"].startswith("bg"):
                    txt = (f"Complexity {ck['complexity']:.2f} against {ck['leaderComplexity']:.2f}: {ck['complexityVerdict']}. Brightness {ck['edge'][0]:.2f} against {ck['leaderEdge'][0]:.2f}: {kept(ck['brightnessKept'])}. "
                           f"Saturation {ck['edge'][1]:.2f} against {ck['leaderEdge'][1]:.2f}: {kept(ck['saturationKept'])}. Hue {ck['edge'][2]}: {kept(ck['hueKept'])}. Distance {ck['distance']:.2f}: {'original' if ck['original'] else 'too close'}.")
                else:
                    txt = f"Brightness {ck['brightness']:.2f} against its background's {ck['backgroundBrightness']:.2f}: {'darker' if ck['darker'] else 'brighter'}."
                row.append(f"{pic} {txt}" + (f" Note: {esc_cell(c['note'])}." if c.get("note") else ""))
            md.append("| " + " | ".join(row) + " |")
    if data.get("themes"):
        tr = data["themes"]["rows"]
        md += ["", "## Our original themes on the leaders' look and feel", "",
               "Roei: \"I want our original themes based on the leading games\". The three leaders by Theo Win Index that have our own frames, each answered by an original theme that keeps its look and feel (background type, palette, measured edge brightness and saturation, reel-window treatment, mechanic) and changes the place, the story and every icon. "
               "The model was given no picture of a leader: the look and feel went into the prompt as words and numbers, and the reel background and symbols were drawn from our own base. "
               "Checks (measured): look and feel kept when our base's edge brightness is within 0.05 and saturation within 0.10 of the leader's, in the same hue family; original when the colour-histogram distance from our base to the leader is at least the list's median nearest distance (0.16), i.e. no closer to its leader than two different listed games are to each other. "
               "Two bases came out darker than their leaders and were colour-graded (gamma and saturation) to the leader's figures; the graded base is shown and marked. Subjects and icons were compared by eye with the leader (read).", "",
               "| Leader | Kept from it | Our theme | Base background | Reel background | High-pay symbols | Royals A K Q J 10 | Specials | Checks |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for r in tr:
            ck = r["checks"]
            c = r["cells"]
            base = c[0].get("graded") or c[0]
            graded = "graded" in c[0]
            ok = lambda b: "kept" if b else "missed"
            e = ck.get("ourEdgeGraded") or ck["ourEdge"]
            bk = ck.get("brightnessKeptGraded", ck["brightnessKept"])
            sk = ck.get("saturationKeptGraded", ck["saturationKept"])
            dist = ck.get("distanceToLeaderGraded", ck["distanceToLeader"])
            checks = (f"Edge brightness {e[0]:.2f} against the leader's {ck['leaderEdge'][0]:.2f}: {ok(bk)}. Saturation {e[1]:.2f} against {ck['leaderEdge'][1]:.2f}: {ok(sk)}. "
                      f"Hue {e[2]} against {ck['leaderEdge'][2]}: {ok(ck['hueKept'])}. Distance to the leader {dist:.2f} (list median {ck['listMedian']:.2f}): {'original' if dist >= ck['listMedian'] else 'too close'}. "
                      f"Reel {ck['reel']:.2f} against base {ck['base']:.2f}: {'darker' if ck['reelDarker'] else 'brighter, as Cash Eruption’s own teal cells are lighter than its hall (read)' if r['key'] == 'comet' else 'brighter (to redraw darker)'}."
                      + (f" Base graded (gamma {c[0]['graded']['gamma']}, saturation x{c[0]['graded']['saturation']}); before grading {ck['ourEdge'][0]:.2f} / {ck['ourEdge'][1]:.2f}." if graded else ""))
            pic = lambda x, lab: f"![{esc_cell(r['title'])}: {lab}, generated]({x['thumb']})"
            md.append(f"| ![{esc_cell(r['leaderName'])}: main screen]({r['leaderThumb']}) {esc_cell(r['leaderName'])} | {esc_cell(r['feel'])} | **{esc_cell(r['title'])}** | "
                      + pic(base, "base" + (" (graded)" if graded else "")) + (" graded" if graded else "") + " | " + " | ".join(pic(x, x["label"]) for x in c[1:]) + f" | {checks} |")
    if data.get("packs"):
        pk = data["packs"]["rows"]
        counts = {"orange": 16, "red": 14, "blue": 13}
        md += ["", "## Original packages by colour popularity", "",
               "Input data: the edge-band hue measured on the 75 screenshots read (orange 16, red 14, blue 13, green 9, magenta 9) and the traits of the top third by Theo Win Index (edge brightness about 0.24, saturation about 0.68; a place with three groups of elements at the edges; a dark opaque reel window). "
               "One original game per most popular hue, its theme named after no listed game; base background drawn first with no reference picture, the other four from that base. "
               "Checks are measured: hue and edge brightness and saturation against the targets; reel background darker than the base; and resemblance, the colour-histogram distance (Bhattacharyya, 0 = same) from the base to the nearest of the 76 list screenshots, against how close the list's games are to each other (median nearest distance "
               + f"{pk[0]['checks']['listMedianNearest']:.2f}). Colour is the only thing this measures; shapes and subjects were compared by eye on the contact sheets (read).", "",
               "| Option | " + " | ".join(c["label"] for c in pk[0]["cells"]) + " | Checks |", "| --- |" + " --- |" * (len(pk[0]["cells"]) + 1)]
        for r in pk:
            ch = r["checks"]
            ok = lambda b: "met" if b else "missed"
            checks = (f"Hue {ch['hueMeasured']} (target {ch['hueTarget']}): {ok(ch['hueMeasured'] == ch['hueTarget'])}. "
                      f"Edge brightness {ch['edgeBrightness']:.2f} (about 0.24): {ok(abs(ch['edgeBrightness'] - 0.24) <= 0.05)}. "
                      f"Edge saturation {ch['edgeSaturation']:.2f} (about 0.68): {ok(abs(ch['edgeSaturation'] - 0.68) <= 0.08)}. "
                      f"Reel {ch['reelBrightness']:.2f} against base {ch['baseBrightness']:.2f}: {ok(ch['reelBrightness'] < ch['baseBrightness'])}. "
                      f"Nearest list game by colour: {esc_cell(ch['nearest']['game'])}, distance {ch['nearest']['distance']:.2f} (list median {ch['listMedianNearest']:.2f}).")
            pics = [f"![{esc_cell(r['title'])}: {esc_cell(c['label'])}, generated]({c['thumb']})" for c in r["cells"]]
            md.append(f"| **{esc_cell(r['title'])}** ({r['hue']}, {counts.get(r['hue'], '')} games) | " + " | ".join(pics) + f" | {checks} |")
    for k, st in enumerate(data.get("extraSets", []), 2):
        md += ["", f"## Ten proposed backgrounds, set {k}: {st['title']}", "", st["why"], "",
               "Each drawn once with the same model and rule as the first ten (no reference picture, the middle left calm for the reels); the figures under each are measured on the picture.", ""]
        for i, it in enumerate(st["items"], 1):
            md += [f"### {k}.{i} {it['title']}", ""]
            if it.get("picture") and (ROOT / "documents" / it["picture"]).exists():
                md += [f"![{esc_cell(it['title'])}, generated]({it['picture']})", ""]
            md += [f"**From:** {it['basis']}. **Scene:** {it['scene']} **Measured:** {it.get('measuredNote', 'not drawn')}.", ""]
    md += ["", "## Sources", "", "| Row | Game | Screenshot | Shows | From |", "| --- | --- | --- | --- | --- |"]
    for e in board["games"]:
        sc = e.get("screen") or {}
        src = sc.get("source", "")
        if sc.get("page"):
            src = f"[{esc_cell(src or 'page')}]({sc['page']})"
        md.append(f"| {e['row']} | {esc_cell(e['game'])} | {sc.get('kind', 'none')} | {esc_cell(sc.get('shows', ''))} | {src} |")
    PAGE.write_text("\n".join(md) + "\n")
    print(f"{PAGE.relative_to(ROOT)}: {len(board['games'])} games, {sum(1 for e in board['games'] if (OUT / (e['key'] + '-thumb.webp')).exists())} screenshots.")


if __name__ == "__main__":
    sys.exit(main())
