"""L2/L3 aus dem Konzept: Leitungslaenge Prüfspitze -> Oszilloskop (hoechstens 60 mm) und Abstand der Buchse zu K_n01. laengen.py <board>  (KiCad-Python)
Kuerzester Weg im Leitungsgraph je Netz zwischen den Pads, Relaiskontakte zaehlen als 0 mm."""
import sys, os, heapq, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew, spec
B = pcbnew.LoadBoard(sys.argv[1]); T = pcbnew.ToMM; G = {}; PAD = {(f.GetReference(), p.GetNumber()): p for f in B.GetFootprints() for p in f.Pads()}; key = lambda p, l: (round(T(p.x), 2), round(T(p.y), 2), l)
def kante(a, b, w): G.setdefault(a, []).append((b, w)); G.setdefault(b, []).append((a, w))
for t in B.GetTracks():
    n = t.GetNetname()
    if t.GetClass() == "PCB_VIA": k = key(t.GetPosition(), "*"); [kante((n, *k), (n, *key(t.GetPosition(), l)), 0) for l in (0, 4, 6, 2)]
    else: kante((n, *key(t.GetStart(), t.GetLayer())), (n, *key(t.GetEnd(), t.GetLayer())), T(t.GetLength()))
def pads(n):   # Knoten innerhalb eines Pads verbinden
    for (r, k), p in PAD.items():
        if p.GetNetname() == n:
            for u in [u for u in G if u[0] == n and len(u) == 4 and p.HitTest(pcbnew.VECTOR2I(pcbnew.FromMM(u[1]), pcbnew.FromMM(u[2])))]: kante((n, r, k), u, math.hypot(u[1] - T(p.GetPosition().x), u[2] - T(p.GetPosition().y)))
def weg(a, b):
    n = PAD[a].GetNetname(); assert n == PAD[b].GetNetname(), (a, b); pads(n) if (n, *a) not in G else None; D = {(n, *a): 0}; Q = [(0, 0, (n, *a))]; c = 0
    while Q:
        d, _, u = heapq.heappop(Q)
        if u == (n, *b): return d
        for v, w in G.get(u, []):
            if d + w < D.get(v, 1e9): D[v] = d + w; c += 1; heapq.heappush(Q, (d + w, c, v))
    return float("nan")
KET = {}
def suche(start, ziel):   # Kette ueber Relaiskontakte: Pol 3 mit 2/4 bzw. 6 mit 5/7 (G6K)
    P = {(r, k): n for n, ps in spec.NETS.items() for r, k in ps}; best = []
    def geh(p, seen, d, w):
        n = P[p]
        for q in spec.NETS[n]:
            q = tuple(q)
            if q == p: continue
            if q[0] == ziel: L = weg(p, q); best.append((d + L, w + [(p, q, round(L, 1))])); continue
            if q[0][0] == "K" and (q[0], q[1] in "234") not in seen and len(seen) < 5:
                for x in ({"3": "24", "2": "3", "4": "3", "6": "57", "5": "6", "7": "6"}.get(q[1], "")):
                    if (q[0], x) in P: geh((q[0], x), seen | {(q[0], q[1] in "234")}, d + weg(p, q), w + [(p, q, round(weg(p, q), 1))])
    geh((start, "1"), {start}, 0, []); return min(best, default=(float("nan"), []))
for n in range(1, 5):
    d, w = suche(f"J{n}01", f"J{n}02"); print(f"Prüfspitze {n} -> Oszilloskop: {d:.1f} mm", "erfüllt" if d <= 60 else "ZU LANG", "| Buchse -> K%d01: %.1f mm |" % (n, w[0][2] if w else -1), " ".join(f"{a[0]}.{a[1]}-{b[0]}.{b[1]}:{l}" for a, b, l in w))
