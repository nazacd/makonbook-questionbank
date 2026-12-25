#!/bin/sh
# after.sh NAME FIRST LAST : after a review: decisions, adjudication staging and the list of items to revise (all rounds)
cd /home/user/makonbook-questionbank; A="python3 temp/evidence/DAY126-150/finish/tools/authored.py"
$A decided; $A missing $2-$3+; $A adjudicate $2-$3+ | grep -v " 0 of"; $A jobs adjudicate $2-$3+; $A problems $1 $2-$3+
python3 - $1 <<'E'
import json,glob,sys
for f in sorted(glob.glob(f'work/revise/in/{sys.argv[1]}-*.json')):
    for x in json.load(open(f)): print(x['day'],x['qid'],[(p['kind'],(p.get('detail') or p.get('reason') or '')[:200],p.get('with_','')) for p in x['problems']])
E
