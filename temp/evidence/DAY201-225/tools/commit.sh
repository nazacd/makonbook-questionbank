#!/bin/sh
# commit.sh MESSAGEFILE : local commit of the batch (the message file holds the subject and the attribution lines of the chat that runs it)
F=$(realpath "$1"); cd "$(git rev-parse --show-toplevel)" && find temp/evidence/DAY201-225 -name __pycache__ -prune -exec rm -rf {} \; ; git add -A $(ls -d $(seq -f DAY%g 201 225) 2>/dev/null) figures temp/evidence/DAY201-225 && git commit -qF "$F" && git log --oneline -1
