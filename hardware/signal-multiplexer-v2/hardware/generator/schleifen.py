"""Schleifen je Netz finden: Segmente, die auf einem doppelten Weg liegen. schleifen.py <board>   (KRT-Python)"""
import os, sys
R = os.path.abspath("tools/KiCadRoutingTools"); sys.path[:0] = [R + "/py_tools", R + "/py_router"]
from check_cycles import net_cyclomatic; from kicad_parser import parse_kicad_pcb
b = parse_kicad_pcb(sys.argv[1]); z = {q.net_id for q in b.zones}; S = {}
for s in b.segments: S.setdefault(s.net_id, []).append(s)
for i, L in S.items():
    V = [v for v in b.vias if v.net_id == i]; P = b.pads_by_net.get(i, []); c, k, _, _ = net_cyclomatic(L, V, P); n = b.nets[i].name
    if c <= 0 or n in ("GND", "PGND", "GND24"): continue
    print(n, "Schleifen", c, "Teile", k, "(Flaeche)" if i in z else "")
    if len(L) > 400: continue
    for s in L:
        c2, k2, _, _ = net_cyclomatic([q for q in L if q is not s], V, P)
        if c2 < c or (k2 <= k and c2 != c): print("    ", (c2, k2), s.layer, [round(x, 3) for x in (s.start_x - 40, s.start_y - 30, s.end_x - 40, s.end_y - 30)], "b", s.width)
