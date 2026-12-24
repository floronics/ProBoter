#!/bin/bash
# Flaechen fuellen, native DRC und check_track_geometry.py nebeneinander: chk.sh <ordner> <board> [zonen | fuellen:NAME,NAME | ohne]   (fuellen: fuer Platinen, die schon Flaechen haben; ohne: nichts fuellen, nur bei reinen Druckaenderungen)
D=$1; PY="/c/Program Files/KiCad/10.0/bin/python.exe"; K=/c/Users/luisk/Documents/GitHub/kicad-design-techtree/skills/kicad-design-techtree
[ -f "$2" ] || { echo "FEHLER: $2 fehlt"; exit 1; }   # sonst wird still der alte Stand geprueft
mkdir -p $D/chk; rm -f $D/chk/drc.json $D/chk/geom.json; cp $D/*.kicad_sch $D/*lib-table $D/chk/; cp $D/mux-v2.kicad_pro $D/mux-v2.kicad_dru .kicad-techtree.json $D/chk/; mkdir -p $D/chk/libs; cp -r libs/. $D/chk/libs/
for e in pro dru; do cp $D/mux-v2.kicad_$e ${2%.kicad_pcb}.kicad_$e; done   # Fuellung braucht Netzklassen und eigene Regeln
if [ "$3" = ohne ]; then cp $2 $D/chk/mux-v2.kicad_pcb; echo "ohne Fuellung"; else "$PY" generator/power.py $2 $D/chk/mux-v2.kicad_pcb ${3:-zonen} | tail -1; fi; cp $D/mux-v2.kicad_pro $D/mux-v2.kicad_dru $D/chk/   # SaveBoard schreibt sonst Standardregeln
"/c/Program Files/KiCad/10.0/bin/kicad-cli.exe" pcb drc --schematic-parity --format json --severity-all -o $D/chk/drc.json $D/chk/mux-v2.kicad_pcb > $D/chk/drc.txt 2>&1 &
.tools/kicad-routing-tools-venv/Scripts/python.exe $K/scripts/check_track_geometry.py $D/chk/mux-v2.kicad_pcb --project-root $D/chk --out $D/chk/geom.json > $D/chk/geom.txt 2>&1 &
wait
python -X utf8 generator/drcshow.py $D/chk/drc.json; tail -16 $D/chk/geom.txt
