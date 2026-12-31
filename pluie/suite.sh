for a in "1920 1080 44 nuit" "1080 1920 40 nuit"; do set -- $a; ven/bin/python cabane.py $1 $2 $3 $PWD/n-$1.png $4 2>&1 | grep -E 'Error|Saved|^Time'; done
ven/bin/python pluie.py n-1920.png eclair-1920.png seg/L L c,f1,f2,f3
ven/bin/python pluie.py n-1080.png eclair-1080.png seg/V V f2
