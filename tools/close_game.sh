#!/bin/bash
# Close one analysed game: the steps the caller takes after an analyst hands back STATUS: complete.
#
#   tools/close_game.sh <ledger id> <run id> <report address> <public game page> "<Title (Provider)>"
#
# Reads:  ../Games-AI-art/runs/<run id>/ (outside raw/), its README.md, records/ and .claude/ changes.
# Writes: in Games-AI-art, the README's Runs row and one commit (run, records, .claude), pushed to the
#         working branch; here, the ledger (`set demo`, `complete` with that commit) and site/index.html,
#         then the tests. It does not commit here, publish the summary or merge: those follow (SKILL.md, step 5).
#
# It stops before any commit when the run (outside raw/) holds anything shaped like a session key.
# Set COMMIT_TRAILER to the attribution lines the session's instructions give (they end the commit message).
set -euo pipefail
G=$1; RUN=$2; REP=$3; DEMO=$4; TITLE=$5
HERE=$(cd "$(dirname "$0")/.." && pwd)
ART=${GAMES_AI_ART:-$HERE/../Games-AI-art}
BRANCH=$(git -C "$ART" rev-parse --abbrev-ref HEAD)
cd "$ART"
if grep -rIl -E "mgckey=|token=[A-Za-z0-9]|session=[A-Za-z0-9]|sessionid=[A-Za-z0-9]|jwt=|IGTGSRID=[A-Za-z0-9]|bp_guid=[A-Za-z0-9]" "runs/$RUN" --exclude-dir=raw; then
  echo "A session key is in the files above: remove it first." >&2
  exit 1
fi
python3 -I - "$RUN" "$REP" "$TITLE" <<'P'
import re, sys
from pathlib import Path
run, rep, title = sys.argv[1:]
p = Path("README.md")
s = p.read_text()
rows = [l for l in s.split("\n") if re.match(r"\| `20\d\d-\d\d-\d\d-\d{4}-", l)]
if run not in s:
    s = s.replace(rows[-1], rows[-1] + f"\n| `{run}` | {title} | {rep} | not made yet | not made yet |")
    p.write_text(s)
P
git add -A README.md "runs/$RUN" records .claude
git commit -q -m "$TITLE: art run and report${COMMIT_TRAILER:+

$COMMIT_TRAILER}"
git push -q origin "$BRANCH"
C=$(git rev-parse --short HEAD)
cd "$HERE"
python3 -I tools/ledger.py set "$G" "demo=$DEMO"
python3 -I tools/ledger.py complete "$G" --run "$ART/runs/$RUN" --report "$REP" --commit "$C"
python3 -I tools/build_site.py | head -1
python3 -I -m unittest discover tests 2>&1 | grep -E "^(OK|FAILED)"
echo "Games-AI-art commit $C on $BRANCH. Next: commit and push here, republish the summary, open and merge the Games-AI-art pull request."
