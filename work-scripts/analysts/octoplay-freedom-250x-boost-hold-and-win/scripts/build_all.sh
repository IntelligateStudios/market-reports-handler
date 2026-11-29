# Rebuilds the run's readings, game screens, package and report from the scratch scripts (argv: none).
set -e
cd /home/user/Games-AI-art
n1=100; n2=97
python3 -I -c "import json,sys; json.dump({'sessions':'three','spins':int(sys.argv[1])+int(sys.argv[2]),'bonus':sys.argv[3]}, open('/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/facts.json','w'))" $n1 $n2 "$(cat /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/bonus.txt)"
python3 -I /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/scripts/analysis_units.py runs/2026-11-27-0959-octoplay-freedom-250x-boost-hold-and-win
python3 -I /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/scripts/analysis_game.py runs/2026-11-27-0959-octoplay-freedom-250x-boost-hold-and-win /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/facts.json
python3 -I /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/scripts/make_gs.py /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win
rm -rf runs/2026-11-27-0959-octoplay-freedom-250x-boost-hold-and-win/game-screens
python3 -I tools/add_game_screens.py runs/2026-11-27-0959-octoplay-freedom-250x-boost-hold-and-win /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/screens /tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/octoplay-freedom-250x-boost-hold-and-win/screens/screens.json
python3 -I tools/build_package.py runs/2026-11-27-0959-octoplay-freedom-250x-boost-hold-and-win | tail -2
python3 -I tools/build_report.py runs/2026-11-27-0959-octoplay-freedom-250x-boost-hold-and-win | tail -2
