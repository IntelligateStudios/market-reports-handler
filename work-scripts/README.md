# Working scripts (kept from the Claude session's scratch folder)

The scripts the main session and each art analyst wrote while handling the market reports (25–29 Nov 2026), kept so that nothing done lives only in a container that can end. They are not tools: each was written for one run and may not run again unchanged. Tools that hold go in `tools/` here or in Games-AI-art's `tools/` and a run's `prep/`.

- `analysts/<game>/` — one art analyst's scratch: play and capture scripts, probes, sheet and reading helpers (scripts, notes and small data only; no captured game files).
- `backgrounds/` — what built `documents/background-recommendations.md` and `background-data.json`: measuring, grids, overlays, `build_doc.py`, and the measured data.
- `close.sh` — closes an analysed game: secrets grep over the run, README row, commit and push in Games-AI-art, ledger `set demo` and `complete`, `build_site.py`, the tests. Usage in its first line.
- `find_demo.js` — the copy used in session; the kept version is `tools/find_demo.js`.
- `rank.py` — typed the July and August reports' rankings into `rankings.json`.
- `lnw/`, `lp3/`, `playson/`, `screen-2026-11-27/`, `probe-freedom/`, `shot*.js`, `screen.py` — probes for demo links and screenshots of the site.

Before they were added (29 Nov 2026) every file was scanned for session keys (`mgckey`, `token`, `session`, `sessionid`, `IGTGSRID`, `bp_guid`, `jwt`): each hit is a pattern in code, none a value, and the placeholder token read from a provider's page appears in no file. Files over 200 KB and anything under `raw/` were left out.
