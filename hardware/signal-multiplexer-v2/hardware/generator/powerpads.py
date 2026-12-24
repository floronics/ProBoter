"""Pads der Leistungsnetze innerhalb und ausserhalb der Leistungsflaechen. Pads ausserhalb haengen nur an schmalen Leitungen und duerfen keinen Laststrom fuehren."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pads, power, spec
def ins(x, y, p):
    c = False; j = len(p) - 1
    for i in range(len(p)):
        (x1, y1), (x2, y2) = p[i], p[j]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        j = i
    return c
for n in power.P:
    o, i = [], []
    for r, p in spec.NETS[n]:
        for x, y in pads.at(r, p) if r in pads.poses else []: (i if any(ins(x, y, q) for l, q in power.P[n] if l != "V") else o).append(f"{r}.{p}({x},{y})")
    print(n, "| innen:", " ".join(i), "| außen:", " ".join(o))
