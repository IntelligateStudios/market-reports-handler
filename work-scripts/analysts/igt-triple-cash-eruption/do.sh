#!/bin/bash
# append one line of steps for live.cjs and wait until it has run
D=/tmp/claude-0/-home-user/87a00f0f-3dd7-525d-9bec-e6c2d6e9173b/scratchpad/analysts/igt-triple-cash-eruption/play3
echo "$1" >> $D/cmd.txt; n=$(grep -c . $D/cmd.txt)
until [ "$(cat $D/done.txt 2>/dev/null)" = "$n" ]; do sleep 1; done
