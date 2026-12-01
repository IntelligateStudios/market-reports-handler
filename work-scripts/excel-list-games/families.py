# scratch: briefs for three background families (1 Dec 2026). Writes families.json and briefs/<id>.json.
import json, os
S = os.path.dirname(os.path.abspath(__file__))
OPT = [
 ("imperial", "Imperial red lattice", "a Chinese imperial palace hall in deep red and gold with carved lattice, lanterns and a gong",
  {"reels": "deep red lacquer with faint gold cloud pattern",
   "fs": "the same palace hall at night lit by many floating golden lanterns, richer gold, a sense of celebration",
   "bonus": "the same palace hall with a huge golden gong glowing in the centre background, gold coins scattered, dramatic warm light",
   "loading": "the palace gate at dusk seen from outside, red doors closed, lanterns lit, empty space in the centre for a logo"}),
 ("volcano", "Volcano temple at dusk", "an ancient stone temple courtyard at the foot of an erupting volcano at dusk",
  {"reels": "dark basalt stone with faint glowing orange lava veins",
   "fs": "the same temple during a full eruption at night, lava rivers brighter, red sky, embers falling",
   "bonus": "inside the volcano crater, a pool of glowing lava below, stone ledges at the sides, intense orange light",
   "loading": "the volcano seen from far across a jungle valley at dusk, smoke rising, empty space in the centre for a logo"}),
 ("storm", "Storm night over the reels", "a night sky of heavy blue storm clouds with lightning at both sides over dark cliffs",
  {"reels": "dark navy glass with a faint cyan electric glow at the edges",
   "fs": "the same storm turned violet and gold, lightning brighter, a sense of power and reward",
   "bonus": "the eye of the storm, a calm glowing circle of light in the clouds above, lightning ringing it, coins of light drifting",
   "loading": "a lighthouse on the cliffs under the storm, beam sweeping, empty space in the centre for a logo"}),
]
RULE = "Same art style, palette, lighting and rendering as the reference picture."
NOTXT = "No text, no logos, no user interface, no people."
CALM = "Keep the middle 60 percent of the width calm and slightly darker where a 5x3 reel window will sit; detail only at the left, right and top edges."
out = []
for key, title, what, v in OPT:
    ref = f"sources/base/{key}.png"
    cols = {
     "reels": ("Reel background", "16:9", f"A flat, front-facing, opaque reel backing panel for a 5x3 slot grid that sits over {what}: five tall columns with thin subtle dividers, {v['reels']}, darker in the middle of each column so symbols read on it, filling the whole image edge to edge. {RULE} No symbols, no frame, no scenery, {NOTXT}"),
     "fs": ("Free spins background", "16:9", f"Slot game free spins background, 16:9 landscape: {v['fs']}. The same place and composition as the reference, so the change reads as the same game in a special mode. {CALM} {RULE} No reels, no symbols, {NOTXT}"),
     "bonus": ("Hold-and-win bonus background", "16:9", f"Slot game hold-and-win bonus background, 16:9 landscape: {v['bonus']}. {CALM} {RULE} No reels, no symbols, {NOTXT}"),
     "loading": ("Loading screen", "16:9", f"Slot game loading screen background, 16:9 landscape: {v['loading']}. {RULE} {NOTXT}"),
     "portrait": ("Base game, portrait", "9:16", f"The same base game background as the reference, recomposed for a phone in portrait 9:16: {what}, detail at the top and bottom and at the edges, the middle calm and slightly darker where a 5x3 reel window will sit. {RULE} No reels, no symbols, {NOTXT}"),
    }
    row = {"key": key, "title": title, "base": ref, "cells": []}
    for c, (label, ar, prompt) in cols.items():
        pid = f"family-{key}-{c}"
        json.dump({"id": pid, "prompt": prompt, "references": [ref], "count": 1, "aspectRatio": ar}, open(f"{S}/briefs/{pid}.json", "w"), indent=1)
        row["cells"].append({"col": c, "label": label, "id": pid, "prompt": prompt})
    out.append(row)
json.dump(out, open(S + "/families.json", "w"), indent=1)
print(sum(len(r["cells"]) for r in out), "briefs")
