#!/bin/bash
# Stufe 5: Masse-Vias, Flaechen, Pruefungen; ueberfluessige Vias und Stummel werden entfernt, danach neue Pruefung: r5.sh <ordner> <board>
D=$1; PY="/c/Program Files/KiCad/10.0/bin/python.exe"
"$PY" generator/route.py export $2 $D/job_s.txt 2 | tail -1
python -W ignore -X utf8 generator/stitch.py suche $D/job_s.txt $D/st.json
"$PY" generator/stitch.py setze $2 $D/st.json $D/s5.kicad_pcb | tail -1
bash generator/chk.sh $D $D/s5.kicad_pcb > $D/chk1.txt; cp $D/s5.kicad_pcb $D/s6.kicad_pcb
for i in 1 2; do "$PY" generator/prune.py $D/s6.kicad_pcb $D/chk/drc.json $D/s6.kicad_pcb; [ $? = 3 ] || break; bash generator/chk.sh $D $D/s6.kicad_pcb > $D/chk1.txt; done
cat $D/chk1.txt
