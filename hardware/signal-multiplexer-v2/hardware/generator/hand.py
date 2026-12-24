"""Handkorrekturen: einzelne Leitungszuege ersetzen, vorher Abstaende exakt pruefen.
hand.py pruefe <job.txt> <hand.json>              (System-Python)
hand.py setze <board> <hand.json> <ziel>          (KiCad-Python)
hand.json: [{"netz", "weg": [[lage,x0,y0,x1,y1],...], "neu": [[lage,breite,[[x,y],...]],...], "via": [[x,y,nx,ny],...], "vianeu": [[x,y],...], "viaweg": [[x,y],...], "tp": {"TPn": [x,y]}}]   Lagen 0 F.Cu, 1 In2.Cu, 2 B.Cu"""
import sys, os, json, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
eq = lambda a, b: abs(a[0] - b[0]) < .012 and abs(a[1] - b[1]) < .012
def ssd(a, b, c, d):
    def ps(p, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; l = dx * dx + dy * dy; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l)) if l else 0; return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)
    o = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    if o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0: return 0
    return min(ps(a, c, d), ps(b, c, d), ps(c, a, b), ps(d, a, b))
def pruefe(job, js):
    L = open(job, encoding="utf-8").read().split("\n"); nk, nn, npd, nz = map(int, L[1].split()); K = [tuple(map(float, l.split())) for l in L[2:2 + nk]]; N = [l.split() for l in L[2 + nk:2 + nk + nn]]; nm = [w[0] for w in N]; clr = [K[int(w[1])][1] for w in N]; O = []
    for l in L[2 + nk + nn:2 + nk + nn + npd]:
        w = l.split(); q = [(float(w[7 + 2 * i]), float(w[8 + 2 * i])) for i in range(int(w[6]))]; O.append(["P", int(w[0]), int(w[1]), q or [(float(w[2]), float(w[3]))], 0 if q else float(w[4]) / 2, float(w[4]) / 2, (float(w[2]), float(w[3]))])
    for l in L[2 + nk + nn + npd + nz + 1:]:
        w = l.split()
        if w and w[0] == "V": O.append(["V", int(w[1]), 7, [(float(w[2]), float(w[3]))], float(w[4]), float(w[5]), (float(w[2]), float(w[3]))])
        elif w: O.append(["S", int(w[1]), 1 << int(w[2]), [(float(w[4]), float(w[5])), (float(w[6]), float(w[7]))], float(w[3]), 0, None])
    H = json.load(open(js, encoding="utf-8")); neu = []; gut = True
    for h in H:
        n = nm.index(h["netz"])
        for l, *s in h.get("weg", []):
            t = [o for o in O if o[0] == "S" and o[1] == n and o[2] == 1 << l and (eq(o[3][0], s[:2]) and eq(o[3][1], s[2:]) or eq(o[3][1], s[:2]) and eq(o[3][0], s[2:]))]
            if not t: print("nicht gefunden:", h["netz"], l, s); gut = False
            for o in t: O.remove(o)
        for x, y, u, v in h.get("via", []):
            t = [o for o in O if o[0] == "V" and o[1] == n and eq(o[3][0], (x, y))]
            if not t: print("Via nicht gefunden:", h["netz"], x, y); gut = False
            for o in t: O.remove(o); neu.append(["V", n, 7, [(u, v)], o[4], o[5], (u, v), h["netz"]])
        for x, y in h.get("viaweg", []): O[:] = [o for o in O if not (o[0] == "V" and o[1] == n and eq(o[3][0], (x, y)))]
        for u, v in h.get("vianeu", []): neu.append(["V", n, 7, [(u, v)], .3, .15, (u, v), h["netz"]])
        for l, b, p in h.get("neu", []):
            for i, (c, d) in enumerate(zip(p, p[1:])):
                neu.append(["S", n, 1 << l, [tuple(c), tuple(d)], b / 2, 0, None, h["netz"]]); w = math.degrees(math.atan2(d[1] - c[1], d[0] - c[0])) % 45
                if min(w, 45 - w) > .4: print("Winkel:", h["netz"], c, d); gut = False
    for a in neu:
        for o in O + [x for x in neu if x is not a]:
            if o[1] == a[1] or not o[2] & a[2]: continue
            q = o[3]; e = min(ssd(a[3][0], a[3][-1], q[i - 1] if len(q) > 1 else q[i], q[i]) for i in range(len(q))) - o[4] - a[4]; c = max(clr[a[1]], clr[o[1]]) if o[1] >= 0 else (clr[a[1]] if len(q) > 1 else .25)
            if e < c - 1e-4: print("zu nah:", a[7], a[0], a[3], "|", nm[o[1]] if o[1] >= 0 else "Bohrung", o[0], [tuple(round(v, 2) for v in t) for t in q[:2]], round(e, 3), "statt", c); gut = False
    print("Handkorrekturen in Ordnung" if gut else "ABGELEHNT"); return gut
def setze(src, js, dst):
    import pcbnew, board, route
    B = pcbnew.LoadBoard(src); F, T = pcbnew.FromMM, pcbnew.ToMM; nm = route.names(B); inv = {v: k for k, v in nm.items()}; LY = [pcbnew.F_Cu, pcbnew.In2_Cu, pcbnew.B_Cu]; mm = lambda p: (T(p.x) - board.OX, T(p.y) - board.OY); P = lambda x, y: pcbnew.VECTOR2I(F(x + board.OX), F(y + board.OY))
    for h in json.load(open(js, encoding="utf-8")):
        N = B.FindNet(inv[h["netz"]]); tr = [t for t in B.GetTracks() if t.GetNetCode() == N.GetNetCode()]; pc = [p.GetPosition() for f in B.GetFootprints() for p in f.Pads() if p.GetNetCode() == N.GetNetCode()]
        def pt(x, y): return next((c for c in pc if abs(mm(c)[0] - x) < .012 and abs(mm(c)[1] - y) < .012), P(x, y))
        for x, y, u, v in h.get("via", []):
            for t in tr:
                if t.GetClass() == "PCB_VIA" and eq(mm(t.GetPosition()), (x, y)): t.SetPosition(P(u, v))
        for x, y in h.get("viaweg", []):
            for t in [t for t in tr if t.GetClass() == "PCB_VIA" and eq(mm(t.GetPosition()), (x, y))]: B.Delete(t)
            tr = [t for t in B.GetTracks() if t.GetNetCode() == N.GetNetCode()]
        for u, v in h.get("vianeu", []): t = pcbnew.PCB_VIA(B); t.SetPosition(P(u, v)); t.SetWidth(F(.6)); t.SetDrill(F(.3)); t.SetNet(N); B.Add(t)
        for l, *s in h.get("weg", []):
            for t in tr:
                if t.GetClass() == "PCB_TRACK" and t.GetLayer() == LY[l] and (eq(mm(t.GetStart()), s[:2]) and eq(mm(t.GetEnd()), s[2:]) or eq(mm(t.GetEnd()), s[:2]) and eq(mm(t.GetStart()), s[2:])): B.Delete(t); break
            tr = [t for t in B.GetTracks() if t.GetNetCode() == N.GetNetCode()]
        for l, b, p in h.get("neu", []):
            for c, d in zip(p, p[1:]): t = pcbnew.PCB_TRACK(B); t.SetStart(pt(*c)); t.SetEnd(pt(*d)); t.SetWidth(F(b)); t.SetLayer(LY[l]); t.SetNet(N); B.Add(t)
    for h in json.load(open(js, encoding="utf-8")):   # Lage von Testpunkten und Bauteilen (Ursprung des Footprints)
        for r, (x, y) in h.get("tp", {}).items(): B.FindFootprintByReference(r).SetPosition(P(x, y))
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("Handkorrekturen gesetzt")
if __name__ == "__main__": sys.exit(0 if pruefe(*sys.argv[2:4]) else 1) if sys.argv[1] == "pruefe" else setze(*sys.argv[2:5])
