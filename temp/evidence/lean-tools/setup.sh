#!/bin/sh
# setup.sh FIRST LAST : prepare one batch of 25 tests by script only (no agents). FIRST is 201, 226, 251 ...
set -e
cd "$(git rev-parse --show-toplevel)"; A=$1; B=$2
[ $((B-A)) = 24 ] && [ $(((A-201)%25)) = 0 ] && [ $A -ge 201 ] || { echo "FIRST must be 201, 226, 251 ... and LAST = FIRST+24"; exit 1; }
python3 -c "import sympy,PIL,resvg_py,rapidfuzz,numpy,sklearn" 2>/dev/null || pip install -q sympy pillow resvg-py rapidfuzz numpy scikit-learn
O=DAY$A-$B; E=temp/evidence/$O
[ -e $E/manifest.json ] && { echo "$E exists already: continue from it, do not set up again"; exit 1; }
for d in $(seq $A $B); do [ ! -e DAY$d ] || echo "WARNING DAY$d exists already: do not write it"; done
mkdir -p $E work/plan work/edit work/pairs work/revise/in work/revise/out
cp -r temp/evidence/lean-tools $E/tools; rm -f $E/tools/setup.sh $E/tools/README.md
sed -i "s/@RANGE@/$O/g; s/@FIRST@/$A/g; s/@LAST@/$B/g; s/@END@/$((B+1))/g; s/@PREV@/$((A-1))/g" $(find $E/tools -type f)
T=$E/tools; python3 $T/corpus.py >/dev/null; python3 $T/blueprint.py | tail -1; python3 $T/variety.py; python3 $T/authored.py batches $A-$B
API=/home/user/nazacd/makonbook-api
[ -d $API ] || git clone -q --depth 1 https://github.com/nazacd/makonbook-api $API || echo "WARNING: attach nazacd/makonbook-api (read only) and clone it to $API; the import check needs it"
[ ! -f $API/temp/bulk_test.go.txt ] || cp $API/temp/bulk_test.go.txt $API/internal/practice/partner_offline_test.go
echo "ready: $E, $(ls -d work/DAY*/batches | wc -l) test plans in work/"
