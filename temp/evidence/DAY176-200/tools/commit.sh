#!/bin/sh
# commit.sh "message" : local checkpoint only; nothing is pushed
cd "$(git rev-parse --show-toplevel)" && find temp/evidence/DAY176-200 -name __pycache__ -prune -exec rm -rf {} \; ; git add -A $(ls -d DAY1[7-9][0-9] DAY200 2>/dev/null) figures temp/evidence/DAY176-200 && git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01FYTMeYsJ3jXr5EjPHrn7hB" && git log --oneline -1
