#!/bin/sh
# commit.sh "message" : local checkpoint only; nothing is pushed
cd "$(git rev-parse --show-toplevel)" && find temp/evidence/DAY101-125 -name __pycache__ -prune -exec rm -rf {} \; ; git add -A DAY1[0-2][0-9] figures temp/evidence/DAY101-125 && git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FYTMeYsJ3jXr5EjPHrn7hB" && git log --oneline -1
