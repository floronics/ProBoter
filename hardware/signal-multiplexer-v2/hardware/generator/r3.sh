#!/bin/bash
# Stufen 4 und 5 auf dem Ergebnis von r2.sh: Testpunkte auf B.Cu suchen und anschliessen, Masse-Vias, Flaechen, Pruefungen: r3.sh <ordner>
D=$1; PY="/c/Program Files/KiCad/10.0/bin/python.exe"
"$PY" generator/route.py export $D/s2.kicad_pcb $D/job_t0.txt TP | tail -1
python -X utf8 generator/testpoints.py suche $D/job_t0.txt $D/tp.json > $D/tp.log; grep -i "kein\|von" $D/tp.log
"$PY" generator/testpoints.py setze $D/s2.kicad_pcb $D/tp.json $D/s3.kicad_pcb | tail -1
"$PY" generator/route.py export $D/s3.kicad_pcb $D/job_t1.txt TP | tail -1
.tools/bin/router.exe $D/job_t1.txt $D/res_t.txt  40 60 6 tp | grep -v "^Runde" | cut -c1-200 | tee $D/tp_route.log
"$PY" generator/route.py import $D/s3.kicad_pcb $D/res_t.txt $D/s4.kicad_pcb | tail -1
# Netze, deren Testpunkt nicht erreicht wurde, samt Testpunkt neu verlegen
O=$(grep "^offen:" $D/tp_route.log | cut -d: -f2 | xargs | tr " " ,)
if [ -n "$O" ]; then
  "$PY" generator/route.py loesche $D/s4.kicad_pcb $O $D/s4o.kicad_pcb | tail -1; "$PY" generator/route.py export $D/s4o.kicad_pcb $D/job_o.txt R:$O | tail -1
  .tools/bin/router.exe $D/job_o.txt $D/res_o.txt 40 60 6 tp | grep -v "^Runde" | cut -c1-200; "$PY" generator/route.py import $D/s4o.kicad_pcb $D/res_o.txt $D/s4.kicad_pcb | tail -1
fi
bash generator/rest.sh $D $D/s4.kicad_pcb $D/s4f.kicad_pcb 3
bash generator/r5.sh $D $D/s4f.kicad_pcb
