#!/usr/bin/env python3
"""Copy a session's scratch scripts into work-scripts/, so they outlive the container.

    python3 -I tools/keep_work_scripts.py <scratch folder>

Reads:  every *.py, *.js, *.mjs, *.cjs and *.sh under <scratch folder> (files up to 200 KB; nothing under
        raw/, node_modules/, __pycache__/ or .cache/), plus small *.json, *.txt and *.md under backgrounds/ and
        under analysts/<game>/scripts|notes/.
Writes: the same paths under work-scripts/, new or changed files only.
Stops, writing nothing, when a file holds a session-key value (a key=value whose value is not a code pattern),
and names the file: remove the value from the scratch copy first.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work-scripts"
CODE = {".py", ".js", ".mjs", ".cjs", ".sh"}
DATA = {".json", ".txt", ".md"}
SKIP = {"node_modules", "__pycache__", "raw", ".cache"}
KEY = re.compile(r"(?i)\b(mgckey|token|session|sessionid|jwt|igtgsrid|bp_guid)=([A-Za-z0-9._~%-]{12,})")


def wanted(rel):
    if any(p in SKIP for p in rel.parts):
        return False
    if rel.suffix.lower() in CODE:
        return True
    parts = rel.parts
    return rel.suffix.lower() in DATA and (
        parts[0] == "backgrounds" or (len(parts) > 2 and parts[0] == "analysts" and parts[2] in ("scripts", "notes"))
    )


def main(scratch):
    scratch = Path(scratch)
    todo, bad = [], []
    for p in sorted(scratch.rglob("*")):
        if not p.is_file() or p.stat().st_size > 200_000:
            continue
        rel = p.relative_to(scratch)
        if not wanted(rel):
            continue
        try:
            text = p.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        if KEY.search(text):
            bad.append(str(rel))
            continue
        dest = OUT / rel
        if not dest.exists() or dest.read_text() != text:
            todo.append((dest, text))
    if bad:
        sys.exit("Session-key values in:\n  " + "\n  ".join(bad))
    for dest, text in todo:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
    print(f"{len(todo)} files new or changed in work-scripts/.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
