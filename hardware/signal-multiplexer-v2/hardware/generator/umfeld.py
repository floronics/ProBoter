"""Umfeld einer Stelle aus dem Export zeigen: umfeld.py <job.txt> <x> <y> [radius] [netz]   Mit Netz: Karte freier Via-Plaetze (O) im Raster 0,1 mm"""
import sys, math
L = open(sys.argv[1], encoding="utf-8").read().split("\n"); X, Y = map(float, sys.argv[2:4]); R = float(sys.argv[4]) if len(sys.argv) > 4 else 2; nk, nn, npd, nz = map(int, L[1].split()); K = [tuple(map(float, l.split())) for l in L[2:2 + nk]]
N = [l.split() for l in L[2 + nk:2 + nk + nn]]; names = [w[0] for w in N]; clr = [K[int(w[1])][1] for w in N]; O = []
for l in L[2 + nk + nn:2 + nk + nn + npd]:
    w = l.split(); n = int(w[0]); q = [(float(w[7 + 2 * i]), float(w[8 + 2 * i])) for i in range(int(w[6]))]; x, y = float(w[2]), float(w[3])
    if abs(x - X) < R + 2 and abs(y - Y) < R + 2: O.append((n, int(w[1]), q or [(x, y)], 0 if q else float(w[4]) / 2, float(w[4]) / 2, "Pad"))
i = 2 + nk + nn + npd + nz
for l in L[i + 1:]:
    w = l.split()
    if not w: continue
    n = int(w[1])
    if w[0] == "V": x, y, r, d = map(float, w[2:6]); q, h, m, t = [(x, y)], r, 7, "Via"
    else: h, a, b, c, e = map(float, w[3:8]); q, m, d, t = [(a, b), (c, e)], 1 << int(w[2]), 0, "Bahn"
    if any(abs(a - X) < R + 2 and abs(b - Y) < R + 2 for a, b in q) or t == "Bahn": O.append((n, m, q, h, d if t == "Via" else 0, t))
def seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; l = dx * dx + dy * dy; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l)) if l else 0; return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
def dist(p, q):
    if len(q) < 3: return seg(p, q[0], q[-1])
    c = False; j = len(q) - 1
    for i in range(len(q)):
        (x1, y1), (x2, y2) = q[i], q[j]
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1: c = not c
        j = i
    return 0 if c else min(seg(p, q[i - 1], q[i]) for i in range(len(q)))
for o in O:
    if dist((X, Y), o[2]) - o[3] < R: print(names[o[0]] if o[0] >= 0 else "-", o[5], "Lagen", [l for l in range(3) if o[1] >> l & 1], [tuple(round(v, 2) for v in p) for p in (o[2] if len(o[2]) < 3 else (min(o[2]), max(o[2])))], "r", round(o[3], 3))
if len(sys.argv) > 5:
    n = names.index(sys.argv[5]); G = 20
    for j in range(-G, G + 1):
        z = ""
        for i in range(-G, G + 1):
            p = (X + i * .1, Y + j * .1); ok = all(dist(p, o[2]) - o[3] >= (.3 + (max(clr[n], clr[o[0]]) if o[0] >= 0 else .25) if o[0] != n else (.35 if o[5] == "Pad" else -1)) for o in O); z += "O" if ok else "+" if not i and not j else "."
        print(f"{Y + j * .1:7.2f} {z}")
