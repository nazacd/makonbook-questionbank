#!/bin/sh
# stage.sh NAME FIRST LAST : prepare drafts, similarity pairs and editor inputs of a group of DAYs, plus the contact sheet
cd /home/user/makonbook-questionbank; T=temp/evidence/DAY126-150/finish/tools; D=$(seq -f DAY%g $2 $3)
python3 $T/authored.py prep $2-$3 | grep -v " staged"; python3 $T/authored.py pairs $1 151-$3; python3 $T/editin.py $D; python3 $T/style.py $D; python3 $T/sheet.py work/sheet.png $D
