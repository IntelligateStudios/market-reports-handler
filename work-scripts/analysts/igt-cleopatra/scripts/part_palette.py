"""Prints the measured palette of single component PNGs with tools/measure.py's own measure(): part_palette.py files..."""
import sys, importlib.util
spec = importlib.util.spec_from_file_location("measure", "/home/user/Games-AI-art/tools/measure.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for f in sys.argv[1:]:
    r = m.measure(f)
    facts = r[0] if isinstance(r, tuple) else r
    pal = facts.get("palette") if isinstance(facts, dict) else None
    if pal is None and isinstance(r, tuple):
        pal = m.palette_from(r[1], r[2])
    print(f.split("components/")[-1], " ".join("%s %d%%" % (p["hex"], round(p["share"] * 100)) for p in pal[:6]))
