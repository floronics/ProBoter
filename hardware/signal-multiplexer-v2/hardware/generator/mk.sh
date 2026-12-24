#!/bin/bash
# Platine aus Schaltplan und poses.json bauen: mk.sh <arbeitsordner>
D=$1; mkdir -p $D; cp .tools/layout-output/place/*.kicad_sch .tools/layout-output/place/*.kicad_pro .tools/layout-output/place/*lib-table $D/; mkdir -p $D/libs; cp -r libs/. $D/libs/; cp design-blocks.json $D/
"/c/Program Files/KiCad/10.0/bin/python.exe" generator/board.py $PWD/$D $PWD/generator/poses.json 2>&1 | grep "geschrieben\|ohne Platz\|Error\|error"
