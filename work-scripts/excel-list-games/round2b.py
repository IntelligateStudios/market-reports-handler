# scratch: second round, second pass (complexity matched to the leaders' measured edge density). Writes briefs/r2b-*.json and round2b.json.
import json, os
S = os.path.dirname(os.path.abspath(__file__))
NO = "No reels, no symbols, no text, no lettering, no numbers, no logos, no buttons, no user interface, no people, no characters."
SHAPE = "The composition is plain, a few large shapes, with the middle calm because a reel board will cover it, but the surfaces carry fine, crisp, clearly visible detail. 16:9 landscape, rich painted casino-slot rendering."
REF = ("The attached image is a screenshot of an existing slot game, given only as a look-and-feel reference. Take from it: its level of surface detail and ornament density, its brightness, colour saturation, lighting and rendering style. "
       "Do not reproduce anything it shows: not its place, architecture, objects, patterns, drawings, characters, logo, words, symbols, reels, frames or interface. Paint a new background for a different, original game: ")
SC = {
 "comet": ("the inside wall of an old stone observatory in deep saturated orange-red, lit warmly from the centre and darker in the corners: large weathered stone blocks with visible mortar lines, a band of finely carved star-and-comet reliefs across the wall, "
           "one stepped stone pier at the far left and far right, each carved with small panels of constellation glyphs, a tall brass brazier with a flame in front of each pier, wide stone steps along the bottom whose risers are carved with a repeating wave-and-star pattern, "
           "and a small round window at the top centre showing a tiny comet. Deep, dark orange-red overall, not bright."),
 "moon": ("a flat rich violet-magenta wall covered edge to edge with a crisp, clearly visible, small repeating tone-on-tone pattern of overlapping cloud scallops, each scallop outlined with a thin lighter violet line, "
          "brighter magenta-violet in the middle and darker at the edges; one round golden full-moon medallion with an embossed rabbit at the left side, ringed by small pink blossoms."),
 "airship": ("a field in two parts meeting in a soft diagonal blend: the left two thirds a dark red glow, darker at the top and warmer orange at the bottom left, with a few thin diagonal ember streaks and small glints; "
             "the right third violet, covered with clearly visible pale-violet engraving-style line drawings like an aged navigation chart: airship blueprints with gondolas and propellers, compass roses and dotted flight routes, with no lettering; one small brass airship near the top right. "
             "No postcards, no paper edges, no trains, no locomotives."),
}
out = {}
for k, sc in SC.items():
    for v, prompt, refs in (("bgA", f"Slot game base background art: {sc} {SHAPE} {NO}", []), ("bgB", f"{REF}{sc} {SHAPE} {NO}", [f"sources/leader/{k}.png"])):
        pid = f"r2b-{k}-{v}"
        json.dump({"id": pid, "prompt": prompt, "references": refs, "count": 1, "aspectRatio": "16:9"}, open(f"{S}/briefs/{pid}.json", "w"), indent=1)
        out[pid] = prompt
json.dump(out, open(S + "/round2b.json", "w"), indent=1)
