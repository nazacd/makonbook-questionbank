#!/bin/bash
# all offline checks of DAY94-100, run from temp/; output goes to final-qa/verification.log
P=evidence/DAY94-100/tools/par94.py
run(){ echo "\$ $*"; "$@" 2>&1; echo "exit $?"; echo; }
run bash -c '(cd tools && python3 -m unittest test_review.py)'
run python3 parallel.py inventory
for d in 94 95 96 97 98 99 100; do run python3 tools/review.py check DAY$d; run python3 $P verify DAY$d; done
run python3 evidence/DAY94-100/final-qa/scripts/math12.py evidence/DAY94-100/final-qa/mathematical-verification.md
run python3 evidence/DAY94-100/tools/final94.py
run git diff --stat origin/main -- $(for d in $(seq 1 93); do echo DAY$d evidence/DAY$d; done)
