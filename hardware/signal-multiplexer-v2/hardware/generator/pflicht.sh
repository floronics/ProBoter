#!/bin/bash
# Alle Pflichtpruefungen auf der gefuellten Platine, VOR dem Bau eines Kandidaten: pflicht.sh <ordner aus chk.sh>   Exit 1, sobald eine fehlschlaegt
C=$1; B=$C/mux-v2.kicad_pcb; PY="/c/Program Files/KiCad/10.0/bin/python.exe"; K=/c/Users/luisk/Documents/GitHub/kicad-design-techtree/skills/kicad-design-techtree/scripts; F=0
melde() { if [ "$2" = 0 ]; then echo "bestanden        $1"; else echo "NICHT BESTANDEN  $1"; F=1; fi; }
python -X utf8 -c "import json,sys; d=json.load(open('$C/drc.json',encoding='utf-8')); sys.exit(bool(d['violations'] or d['unconnected_items'] or d['schematic_parity']))"; melde "DRC, offene Netze, Schaltplanabgleich" $?
python -X utf8 -c "import json,sys; sys.exit(not json.load(open('$C/geom.json',encoding='utf-8'))['pass'])"; melde "Leitungsgeometrie" $?
"$PY" $K/check_serial_mark.py $B --out $C/serial.json >/dev/null 2>&1; melde "Seriennummernfeld" $?
"$PY" $K/check_mounting_holes.py $B --manifest manufacturing.json --out $C/holes.json >/dev/null 2>&1; melde "Schraubbohrungen" $?
"$PY" $K/check_probe_access.py $B --project-root . --out $C/probe.json >/dev/null 2>&1; melde "Messpunkte von einer Seite" $?
"$PY" generator/via_paste.py $B >$C/via_paste.txt 2>/dev/null; melde "Vias in Lötpaste" $?
.tools/kicad-routing-tools-venv/Scripts/python.exe -X utf8 generator/druck_check.py $B >$C/druck.txt 2>&1; melde "Bestückungsdruck in den Gerber-Daten frei von Pads" $?
exit $F
