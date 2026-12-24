#!/bin/bash
# branches.sh : table of every remote branch, its commit and the highest DAY package it holds (run from temp/)
cd "$(git rev-parse --show-toplevel)"; git fetch -q origin
{ echo '| Branch | Commit | Date | Highest DAY in temp/ |'; echo '|---|---|---|---|'
for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep '/' | grep -v '/HEAD$'); do
  h=$(git rev-parse --short=10 $b); [ $b = origin/main ] && h="$h (this task started at ade92db038)"
  d=$(git ls-tree --name-only $b temp/ | grep -oE '/DAY[0-9]+$' | tr -d / | sort -V | tail -1); echo "| $b | $h | $(git log -1 --format=%cs $b) | ${d:-none} |"; done; } > temp/evidence/DAY94-100/branches.txt
