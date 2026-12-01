# scratch: original themes on the three leaders' look and feel (1 Dec 2026). Writes themes.json and briefs/<id>.json.
# The leader's look and feel is given in words and numbers only; no picture of the leader is passed to the model.
import json, os
S = os.path.dirname(os.path.abspath(__file__))
STYLE = "polished casual-casino style with soft 3D rendering, highly saturated colour"
NO = "No text, no logos, no user interface, no people."
T = [
 ("comet", "Comet Observatory", "igt-cash-eruption", "Cash Eruption",
  "Scene: a stone hall seen straight on, one hot light source behind the middle, a live flame at each side; opaque teal reel cells; fire orbs as cash prizes; warm orange-red light, very saturated (edge brightness 0.19, saturation 0.81)",
  "the inside of an ancient mountain-top observatory seen straight on, carved stone arches and brass star charts at the left and right, a great open dome at the top through which a blazing orange comet falls, two brass braziers burning at the sides, warm orange-red light, very saturated colour, edge areas dark (brightness about 0.19)",
  "deep teal enamel cells with a faint star-map pattern and thin gold dividers",
  ["a blazing comet with a golden tail", "a brass astrolabe", "a glowing fire crystal", "a golden star-map scroll with a ruby seal"],
  "a glowing fire meteor coin"),
 ("moon", "Jade Moon Festival", "igt-money-gong-empress", "Money Gong Empress",
  "Pattern field: a violet patterned wall with one gold ornament at the left; opaque violet columns in a gold frame; violet and gold, very saturated (edge brightness 0.21, saturation 0.84)",
  "a deep violet silk wall with an embroidered pattern of clouds and rabbits, a large golden full-moon disc ornament at the left edge, a gold rail along the top, soft glow, violet and gold, very saturated colour, edge areas dark (brightness about 0.21)",
  "rich violet lacquer columns with a faint cloud pattern, framed in gold",
  ["a golden moon cake with an embossed rabbit", "a jade rabbit figurine", "a silver crescent-moon amulet", "a golden osmanthus flower branch"],
  "a gold coin embossed with a full moon"),
 ("airship", "Sky Ferry Express", "octoplay-fire-rail-express-hold-and-win", "Fire Rail Express Hold And Win",
  "Split field: warm fire on one side, violet on the other, dark around a gold vehicle; opaque near-black reel window; jackpot plaques above; red and violet (edge brightness 0.23, saturation 0.73)",
  "a sky split in two: a fiery red-orange sunset on the left half and a deep violet night with vintage travel stamps on the right half, a brass-and-gold airship ferry at the upper left, sparks and cloud wisps, the middle dark, red and violet, edge areas dark (brightness about 0.23)",
  "near-black panels with a thin gold rivet trim",
  ["a brass airship", "a golden navigator's compass", "a leather travel trunk with brass corners", "a pilot's goggles on a gold medal"],
  "a gold coin embossed with a propeller"),
]
out = []
for key, title, leader, lname, feel, scene, reels, highs, coin in T:
    row = {"key": key, "title": title, "leader": leader, "leaderName": lname, "feel": feel, "cells": []}
    items = [
     ("base", "Base background", "16:9", False, f"Slot game base background art, 16:9 landscape, {STYLE}: {scene}. Keep the middle 60 percent of the width calm and darker where a 5x3 reel window will sit; detail only at the left, right and top edges. No reels, no symbols, {NO}"),
     ("reels", "Reel background", "16:9", True, f"A flat front-facing opaque reel backing for a 5x3 slot grid, filling the whole image edge to edge with no scenery: {reels}, darker than the reference background, darkest in the middle of each column. Same style as the reference. No symbols, {NO}"),
     ("highs", "High-pay symbols", "1:1", True, f"Four slot machine high-pay symbol icons in a 2 by 2 grid on a plain very dark background, each centred with space around it: {', '.join(highs)}. Same art style, palette and lighting as the reference, bold readable silhouettes, glossy, lit from the top left. {NO}"),
     ("royals", "Royals A K Q J 10", "16:9", True, "Five slot machine low-pay card symbols in one row on a plain very dark background: the letters A, K, Q, J and the number 10, each a chunky stylised glossy character in a different colour of the reference's palette with a thin dark outline. Only these five characters, no other text, no logos."),
     ("specials", "Specials: wild, scatter, coin", "16:9", True, f"Three slot machine special symbol icons in one row on a plain very dark background, same style and palette as the reference: a WILD badge with the word WILD in the theme's ornament, a BONUS emblem of the theme with the word BONUS, and {coin} with no number. Only the words WILD and BONUS, no logos."),
    ]
    for col, label, ar, ref, prompt in items:
        pid = f"theme-{key}-{col}"
        row["cells"].append({"col": col, "label": label, "id": pid, "prompt": prompt})
        json.dump({"id": pid, "prompt": prompt, "references": [f"sources/base/{key}.png"] if ref else [], "count": 1, "aspectRatio": ar}, open(f"{S}/briefs/{pid}.json", "w"), indent=1)
    out.append(row)
json.dump(out, open(S + "/themes.json", "w"), indent=1)
print("ok")
