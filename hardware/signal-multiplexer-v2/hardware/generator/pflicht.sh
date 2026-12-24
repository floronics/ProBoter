#!/bin/bash
# Alle Pflichtpruefungen auf der gefuellten Platine, VOR dem Bau eines Kandidaten: pflicht.sh <ordner aus chk.sh>   Exit 1, sobald eine fehlschlaegt
# Die Pruefungen haengen nicht voneinander ab und laufen gleichzeitig.
C=$(cygpath -m "$1"); B=$C/mux-v2.kicad_pcb; PY="/c/Program Files/KiCad/10.0/bin/python.exe"; K=/c/Users/luisk/Documents/GitHub/kicad-design-techtree/skills/kicad-design-techtree/scripts; V=${KRT_PY:-.tools/kicad-routing-tools-venv/Scripts/python.exe}; I=(); N=()
los() { N+=("$1"); shift; "$@" >"$C/pflicht_${#N[@]}.txt" 2>&1 & I+=($!); }
los "DRC, offene Netze, Schaltplanabgleich" python -X utf8 -c "import json,sys; d=json.load(open('$C/drc.json',encoding='utf-8')); sys.exit(bool(d['violations'] or d['unconnected_items'] or d['schematic_parity']))"
los "Leitungsgeometrie" python -X utf8 -c "import json,sys; sys.exit(not json.load(open('$C/geom.json',encoding='utf-8'))['pass'])"
los "Seriennummernfeld" "$PY" $K/check_serial_mark.py $B --out $C/serial.json
los "Schraubbohrungen" "$PY" $K/check_mounting_holes.py $B --manifest manufacturing.json --out $C/holes.json
los "Messpunkte von einer Seite" "$PY" $K/check_probe_access.py $B --project-root . --out $C/probe.json
los "Vias in Lötpaste" "$PY" generator/via_paste.py $B
los "Bestückungsdruck in den Gerber-Daten frei von Pads" $V -X utf8 generator/druck_check.py $B
los "Paargeometrie der LAN-Leitungen" "$PY" -X utf8 $K/check_pair_geometry.py manufacturing.json --board $B --out $C/pairs.json
los "Minuszeichen im Druck waagrecht" "$PY" -X utf8 generator/polzeichen.py $B
F=0; for i in "${!I[@]}"; do if wait ${I[$i]}; then echo "bestanden        ${N[$i]}"; else echo "NICHT BESTANDEN  ${N[$i]} (pflicht_$((i+1)).txt)"; F=1; fi; done
exit $F
