#!/bin/sh
# stage.sh FIRST LAST : build the review inputs, the editor inputs and a figure sheet
cd /home/user/makonbook-questionbank; T=temp/evidence/DAY301-325/tools; D=$(seq -f DAY%g $1 $2)
python3 $T/authored.py prep $1-$2; python3 $T/editin.py $D; python3 $T/style.py $D | head -4; python3 $T/sheet.py work/sheet.png $D
