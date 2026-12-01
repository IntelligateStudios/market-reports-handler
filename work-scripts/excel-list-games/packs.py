# scratch: three original packages by colour popularity (1 Dec 2026). Writes packs.json and briefs/<id>.json.
# Step "base" first (no reference), then the other four with the row's base picture as reference.
import json, os, sys
S = os.path.dirname(os.path.abspath(__file__))
STYLE = "polished casual-casino style with soft 3D rendering"
P = [
 ("sunforge", "Sun Forge", "orange", "a giant ancient foundry where molten gold is poured from the sun: stone furnaces and glowing crucibles at the left and right, chains and gears along the top, warm orange light, edge brightness moderate, the middle calm and darker",
  "molten-gold metal", ["a heavy golden anvil", "a glowing forge hammer", "a stack of gold ingots", "a sun-shaped gold medallion with a ruby"]),
 ("carnival", "Crimson Carnival", "red", "an old-fashioned circus big top at night seen from inside: red and cream striped tent walls at the sides, string lights and trapeze rigging along the top, red spotlights, the middle calm and darker",
  "red lacquer and brass", ["a ringmaster's top hat with gold band", "a pair of strongman dumbbells", "a juggler's set of glowing pins", "a golden circus ticket booth bell"]),
 ("reef", "Thunder Reef", "blue", "a deep blue coral reef under a storm-lit sea surface: coral towers and kelp at the left and right, lightning flickering through the water surface at the top, blue light, the middle calm and darker",
  "blue sea glass and silver", ["a silver trident", "a giant glowing pearl in an open shell", "an armoured seahorse", "a spiral conch shell with gold trim"]),
]
NO = "No text, no logos, no user interface, no people."
out = []
for key, title, hue, scene, mat, highs in P:
    row = {"key": key, "title": title, "hue": hue, "cells": []}
    items = [
     ("base", "Base background", "16:9", [], f"Slot game base background art, 16:9 landscape, {STYLE}: {scene}. Dominant hue {hue}. Keep the middle 60 percent of the width calm and slightly darker where a 5x3 reel window will sit; detail only at the left, right and top edges. No reels, no symbols, {NO}"),
     ("reels", "Reel background", "16:9", ["base"], f"A flat front-facing opaque reel backing panel for a 5x3 slot grid, filling the whole image edge to edge with no scenery: five tall columns with thin dividers, made of {mat} in the {hue} palette of the reference, darkest in the middle of each column. Same style as the reference. No symbols, {NO}"),
     ("highs", "High-pay symbols", "1:1", ["base"], f"Four slot machine high-pay symbol icons in a 2 by 2 grid on a plain very dark background, each centred in its cell with space around it: {', '.join(highs)}. Same art style, palette and lighting as the reference, {mat} materials, bold readable silhouettes, glossy, lit from the top left. {NO}"),
     ("royals", "Royals A K Q J 10", "16:9", ["base"], f"Five slot machine low-pay card symbols in one row on a plain very dark background: the letters A, K, Q, J and the number 10, each a chunky stylised character in {mat}, each a different colour of the {hue}-led palette of the reference, glossy with a thin dark outline. Only these five characters, no other text, no logos."),
     ("specials", "Specials: wild, scatter, coin", "16:9", ["base"], f"Three slot machine special symbol icons in one row on a plain very dark background, in the same style and palette as the reference: a WILD symbol (an ornate {mat} badge with the word WILD), a SCATTER symbol (a glowing emblem of the theme with the word BONUS), and a cash coin symbol (a thick gold coin with an embossed theme emblem and no number). Only the words WILD and BONUS, no logos."),
    ]
    for col, label, ar, refs, prompt in items:
        pid = f"pack-{key}-{col}"
        row["cells"].append({"col": col, "label": label, "id": pid, "prompt": prompt, "refs": refs})
        json.dump({"id": pid, "prompt": prompt, "references": [f"sources/base/{key}.png"] if refs else [], "count": 1, "aspectRatio": ar}, open(f"{S}/briefs/{pid}.json", "w"), indent=1)
    out.append(row)
json.dump(out, open(S + "/packs.json", "w"), indent=1)
print("briefs written")
