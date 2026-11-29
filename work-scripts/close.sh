#!/bin/bash
# close.sh <ledger id> <run id> <report url> <demo> "<Title (Provider)>"
set -e
G=$1; RUN=$2; REP=$3; DEMO=$4; TITLE=$5
cd /home/user/Games-AI-art
if grep -rIl -E "mgckey=|token=[A-Za-z0-9]|session=[A-Za-z0-9]|sessionid=[A-Za-z0-9]|jwt=|IGTGSRID" runs/$RUN --exclude-dir=raw; then echo SECRET; exit 1; fi
python3 - "$RUN" "$REP" "$TITLE" <<'P'
import sys,re
from pathlib import Path
run,rep,title=sys.argv[1:]
p=Path('README.md'); s=p.read_text()
rows=[l for l in s.split('\n') if re.match(r'\| `20\d\d-\d\d-\d\d-\d{4}-',l)]
last=rows[-1]
if run not in s:
    s=s.replace(last,last+f"\n| `{run}` | {title} | {rep} | not made yet | not made yet |")
    p.write_text(s)
P
git add -A README.md runs/$RUN records .claude
git commit -q -m "$TITLE: art run and report

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XzMt9VHuFKVy6RvPSg4a9b"
git push -q origin claude/market-research-slot-games-yh6cnm 2>&1 | tail -1
C=$(git rev-parse --short HEAD)
cd /home/user/market-reports-handler
python3 -I tools/ledger.py set $G demo=$DEMO
python3 -I tools/ledger.py complete $G --run /home/user/Games-AI-art/runs/$RUN --report $REP --commit $C
python3 -I tools/build_site.py | head -1
python3 -I -m unittest discover tests 2>&1 | grep -E "^(OK|FAILED)"
