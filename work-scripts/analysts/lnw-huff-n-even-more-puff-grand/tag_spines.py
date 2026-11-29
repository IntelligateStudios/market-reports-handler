#!/usr/bin/env python3
"""Say in a generic-reader manifest which skeleton each cut part belongs to, so tools/render_spine.py can try it.

    python3 -I tag_spines.py <run dir>

The generic reader lists skeletons and cuts their atlases but does not join the two. Here a part belongs to the
skeleton whose name its atlas carries (prepare_raw.py gives a skeleton and its atlas pages one name).
Reads and rewrites <run>/manifest.json (`components[].spine`).
"""
import json, os, sys
path = os.path.join(sys.argv[1], "manifest.json")
m = json.load(open(path))
names = {s["name"] for s in m["spines"]}
n = 0
for c in m["components"]:
    if c["atlasName"] in names:
        c["spine"] = c["atlasName"]
        n += 1
json.dump(m, open(path, "w"), indent=1)
print(n, "parts joined to", len(names), "skeletons")
