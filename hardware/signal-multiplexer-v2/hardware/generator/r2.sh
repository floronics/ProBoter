#!/bin/bash
# Stufen 1 bis 3 auf einer Kopie, danach native DRC und Geometriepruefung nebeneinander: r2.sh <ordner> [sekunden] [stufe] [faeden]
export ROUTER; D=$1; S=${2:-150}; ST=${3:-2}; T=${4:-8}; PY="/c/Program Files/KiCad/10.0/bin/python.exe"
"$PY" generator/highspeed.py $D/mux-v2.kicad_pcb $D/s1.kicad_pcb && "$PY" generator/power.py $D/s1.kicad_pcb $D/s1v.kicad_pcb vias | head -1 | cut -c1-150
"$PY" generator/route.py export $D/s1v.kicad_pcb $D/job.txt $ST | tail -1
sha256sum generator/router.cpp $D/job.txt | cut -c1-90 > $D/router.log; echo "router.exe job.txt res.txt 80 $S $T" >> $D/router.log
${ROUTER:-.tools/bin/router.exe} $D/job.txt $D/res.txt 80 $S $T | stdbuf -oL cut -c1-260 | tee -a $D/router.log | tail -14
"$PY" generator/route.py import $D/s1v.kicad_pcb $D/res.txt $D/s2.kicad_pcb | tail -1
[ "$5" = nur ] && exit 0
bash generator/r3.sh $D
