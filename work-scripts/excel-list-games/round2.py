# scratch: second round of "our themes on the leaders" (1 Dec 2026): backgrounds and reels only, two attempts each.
# A = prompt alone. B = prompt + the leader's base-game screenshot as reference (Roei's explicit ask for this table).
# Writes round2.json and briefs/<id>.json. Reels B briefs also reference our own background B (sources/base/<key>-B.png).
import json, os
S = os.path.dirname(os.path.abspath(__file__))
NO = "No reels, no symbols, no text, no letters, no numbers, no logos, no buttons, no user interface, no people, no characters."
SIMPLE = ("Keep it as simple as a classic casino slot backdrop: large flat painted shapes, very little small detail, soft even lighting, no dramatic depth or atmosphere, "
          "the middle of the picture plain and calm because a reel board will cover it.")
REF_BG = ("The attached image is a screenshot of an existing slot game, given only as a look-and-feel reference. Take from it: how simple and flat its background is, its level of detail, "
          "its composition density, its brightness, colour saturation, lighting and painting style. Do not reproduce its place, architecture, objects, characters, logo, symbols, numbers, reels, frames or interface. "
          "Paint a new background for a different, original game: ")
REF_REEL = ("Two images are attached. The first is a screenshot of an existing slot game, given only as a look-and-feel reference: look at the panel behind its symbols (the reel window) and take how plain and flat it is, "
            "its level of detail, how its cells or columns are divided, and how dark it is against the background. Do not reproduce its symbols, its frame ornament, its logo, numbers or interface. "
            "The second image is our own game's background: match its palette and style. Draw only this: ")
T = [
 dict(key="comet", title="Comet Observatory", leader="igt-cash-eruption", leaderName="Cash Eruption", grid="5x3",
      complexity="plain: flat orange-red stone-block walls, a stepped pier and a small torch at each side, simple steps at the bottom",
      scene=("the inside wall of an old stone observatory in bright saturated orange and red: big plain stone blocks, one stepped stone pier at the far left and far right, "
             "a small brass brazier with a flame beside each pier, wide plain steps along the bottom, and a small round window near the top centre showing a tiny orange comet on dark blue sky."),
      reel=("a flat reel board backing seen straight on, filling the image: a grid of 5 columns and 3 rows of plain deep-teal square cells, each with a very faint star-dot pattern, "
            "thin brass dividers between cells and a thin plain brass border."), reelAR="16:9"),
 dict(key="moon", title="Jade Moon Festival", leader="igt-money-gong-empress", leaderName="Money Gong Empress", grid="5x3",
      complexity="very plain: a flat violet wall with a faint wave pattern and one gold medallion at the left",
      scene=("a flat rich violet wall with a very faint tone-on-tone pattern of small clouds, slightly lighter in the middle and darker at the edges, "
             "and one round golden full-moon medallion with a simple embossed rabbit at the left side, ringed by small pink blossoms."),
      reel=("a flat reel board backing seen straight on, filling the image: 5 tall plain violet columns, each a soft vertical gradient slightly lighter in its centre, "
            "thin gold dividers between the columns and a thin plain gold border."), reelAR="16:9"),
 dict(key="airship", title="Sky Ferry Express", leader="octoplay-fire-rail-express-hold-and-win", leaderName="Fire Rail Express Hold And Win", grid="3x3",
      complexity="very plain: a dark red field with a few diagonal sparks on the left two thirds, a flat violet field with a faint postcard pattern on the right third",
      scene=("a field split by a soft diagonal: the left two thirds a dark red glow with a few thin diagonal ember streaks, the right third a flat violet with a very faint tone-on-tone pattern of travel stamps and compass roses, "
             "and one small brass airship near the top right."),
      reel=("a flat reel board backing seen straight on, filling the image: a grid of 3 columns and 3 rows of plain near-black square panels, thin brass dividers and a thin plain brass border with small rivets."), reelAR="1:1"),
]
out = []
for t in T:
    k = t["key"]; cells = []
    def brief(pid, prompt, refs, ar):
        json.dump({"id": pid, "prompt": prompt, "references": refs, "count": 1, "aspectRatio": ar}, open(f"{S}/briefs/{pid}.json", "w"), indent=1)
        return {"id": pid, "prompt": prompt, "references": refs}
    pA = f"Slot game base background art, 16:9 landscape, flat painted casual-casino style, bright and saturated: {t['scene']} {SIMPLE} {NO}"
    pB = f"{REF_BG}{t['scene']} {SIMPLE} 16:9 landscape. {NO}"
    rA = f"Slot game art: {t['reel']} Flat, plain, opaque, with no scenery and no perspective. No symbols, no text, no letters, no numbers, no logos, no interface."
    rB = f"{REF_REEL}{t['reel']} Flat, plain, opaque, with no scenery and no perspective. No symbols, no text, no letters, no numbers, no logos, no interface."
    cells.append(dict(col="bgA", label="Background A: prompt only", **brief(f"r2-{k}-bgA", pA, [], "16:9")))
    cells.append(dict(col="bgB", label="Background B: prompt + leader's screen", **brief(f"r2-{k}-bgB", pB, [f"sources/leader/{k}.png"], "16:9")))
    cells.append(dict(col="reelA", label="Reels A: prompt only", **brief(f"r2-{k}-reelA", rA, [], t["reelAR"])))
    cells.append(dict(col="reelB", label="Reels B: prompt + leader's screen", **brief(f"r2-{k}-reelB", rB, [f"sources/leader/{k}.png", f"sources/base/{k}-B.png"], t["reelAR"])))
    out.append(dict(key=k, title=t["title"], leader=t["leader"], leaderName=t["leaderName"], grid=t["grid"], leaderComplexity=t["complexity"], cells=cells))
json.dump(out, open(S + "/round2.json", "w"), indent=1)
print("ok")
