#!/bin/bash
# Netze mit verbliebenen Geometriefehlern einzeln neu verlegen, Rest bleibt liegen: rest.sh <ordner> <board> <ziel> [runden]
D=$1; S=$2; Z=$3; PY="/c/Program Files/KiCad/10.0/bin/python.exe"; OHNE=LAN_TX_P,LAN_TX_N,LAN_RX_P,LAN_RX_N; cp $S $Z; cp $D/mux-v2.kicad_pro ${Z%.kicad_pcb}.kicad_pro
for i in $(seq 1 ${4:-3}); do
  "$PY" generator/route.py export $Z $D/job_f.txt 2 | tail -1
  .tools/bin/finish.exe $D/job_f.txt $D/edits.txt $OHNE > $D/finish$i.log 2>&1; grep "Verst\|Rest\|nach" $D/finish$i.log
  "$PY" generator/route.py edit $Z $D/edits.txt $Z | tail -1
  L=$(grep "^Rest" $D/finish$i.log | cut -d" " -f2 | grep -v "^P\?GND\|^LAN_XO\|^LAN_XI" | paste -sd,); [ -z "$L" ] && break; [ $i = ${4:-3} ] && break
  "$PY" generator/route.py loesche $Z $L $D/r_t.kicad_pcb | tail -1; cp $D/mux-v2.kicad_pro $D/r_t.kicad_pro
  "$PY" generator/route.py export $D/r_t.kicad_pcb $D/job_r.txt R:$L | tail -1
  .tools/bin/router.exe $D/job_r.txt $D/res_r.txt 30 60 8 tp | grep "offen:\|Konflikt \|Leitung" | cut -c1-160
  "$PY" generator/route.py import $D/r_t.kicad_pcb $D/res_r.txt $D/r_n.kicad_pcb | tail -1
  if grep -q "^N [^ ]* 1" $D/res_r.txt; then echo "offene Netze, alter Stand bleibt"; break; fi
  cp $D/r_n.kicad_pcb $Z; done
