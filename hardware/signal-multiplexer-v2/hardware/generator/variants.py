"""Varianten der Grobanordnung: gespiegelte Bereiche, Vergleich der Leitungslaengen (minimaler Baum je Netz, Manhattan)."""
import sys, json, re, place, spec
geo = json.load(open(sys.argv[1])); P = {k: tuple(v) for k, v in json.load(open(sys.argv[2])).items() if k != "SN"}; out = sys.argv[3]
grp = {r: n for n, g in place.GROUPS.items() for r in g["refs"]}
def mir(sel, ax):
    return {r: ((2 * ax - x, y, a) if grp.get(r, "")[:2] in sel else (x, y, a)) for r, (x, y, a) in P.items()}
low = "01 02 09 10 11 12 13 14 15 16".split()
V = {"V1": P, "V2": mir(low, 100), "V3": mir("09 10 11 16".split(), 63.0)}
def mst(poses, n, flip):
    q = []
    for r, p in spec.NETS[n]:
        if r not in poses: continue
        a = next(a for a in geo[r]["pads"] if a[0] == p); c = place.rotp(poses[r][2], a[1], a[2]); s = -1 if r in flip else 1; q.append((poses[r][0] + s * c[0], poses[r][1] + c[1]))
    L, t = 0, q[:1]; q = q[1:]
    while q:
        d, v = min((abs(u[0] - v[0]) + abs(u[1] - v[1]), v) for u in t for v in q); L += d; t.append(v); q.remove(v)
    return L
K = {"DMM- und Messbusse": r"DMM_.*|GEN_BUS|SENSE_.*|IQ.*", "ISENSE, IS_RAW, OC": r"ISENSE_.|IS._RAW|OC_.*|BYP_.*", "ADC- und Kopfsignale": r"DIG\d_ADC|HEAD\d_ADC|VTEST|DIG\d_SEL", "Treiberbus": r"SER.*|SRCK.*|RCK.*|G_N|OUT_EN", "Spulenleitungen": r"DRV_.*", "LAN und SPI": r"LAN_.*", "alle Signale": r"(?!GND|PGND|\+5V$|\+3V3$|VCOIL|GND24).*"}
print("| Netzklasse | " + " | ".join(V) + " |\n|---|" + "---:|" * len(V))
for k, e in K.items():
    print(f"| {k} | " + " | ".join("%.0f mm" % sum(mst(p, n, {r for r in p if p[r][0] != P[r][0]}) for n in spec.NETS if re.fullmatch(e, n)) for p in V.values()) + " |")
for v, p in V.items(): place.draw(geo, p, f"{out}/{v}.png", 5)
