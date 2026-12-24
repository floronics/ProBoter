"""Stufe 4: Testpunkte auf B.Cu platzieren.
testpoints.py suche <job.txt> <tp.json>        sucht freie Plaetze nah am Netz (System-Python, Kupfer aus dem Export von route.py)
testpoints.py setze <board> <tp.json> <ziel>   verschiebt die Testpunkte (KiCad-Python)"""
import sys, os, json, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R, PITCH, THT = 0.75, 3.0, 1.6   # Pad-Radius, Mindestabstand der Testpunkte, Abstand zu bedrahteten Pads (Tastspitze kommt vorbei)
NEAR = {"TP902": (131, 120), "TP903": (133, 130), "TP1001": (155, 90), "TP505": (30, 20), "TP904": (145, 100), "TP1009": (150, 66), "TP605": (25, 90), "TP705": (75, 90), "TP802": (108, 95)}   # Masse: Bezugspunkt der Gruppe
FEST = {"TP901": (167.8, 116.6), "TP905": (174.0, 115.0)}   # 24-V-Seite: von Hand, TP901 mit eigenem Via in der Flaeche +24V_F
def suche(job, out):
    import numpy as np, spec, plan, power
    L = open(job).read().split("\n"); W, H = map(float, L[0].split()); nk, nn, np_, nz = map(int, L[1].split()); i = 2 + nk
    nets = [l.split()[0] for l in L[i:i + nn]]; kl = [int(l.split()[1]) for l in L[i:i + nn]]; clr = [float(l.split()[1]) for l in L[2:2 + nk]]; i += nn; seg, tht = [], []   # seg: netz, x0,y0,x1,y1, halbe breite, lage(2=B,0=F,9=alle)
    for l in L[i:i + np_]:
        w = l.split(); n, m, x, y, d, hole = int(w[0]), int(w[1]), float(w[2]), float(w[3]), float(w[4]), int(w[5])
        if hole: seg.append((-1, x, y, x, y, d / 2 + .1, 9)); tht.append((x, y, d / 2)); continue
        p = np.array(w[7:], float).reshape(-1, 2); r = max(np.ptp(p[:, 0]), np.ptp(p[:, 1])) / 2
        if d > 0: tht.append((x, y, r))
        if m & 4: seg.append((n, x, y, x, y, r, 9 if d > 0 else 2))
        else: seg.append((n, x, y, x, y, .1, 0))
    i += np_ + nz
    for l in L[i + 1:i + 1 + int(L[i])]:
        w = l.split(); n = int(w[1])
        if w[0] == "V": x, y, r = map(float, w[2:5]); seg.append((n, x, y, x, y, r, 9))
        else: seg.append((n, *map(float, w[4:8]), float(w[3]), {0: 0, 1: 1, 2: 2}[int(w[2])]))
    S = np.array(seg); T = np.array(tht); done = dict(FEST); ix = {n: k for k, n in enumerate(nets)}; ins = power.inside
    tps = sorted((r, n) for n, ps in spec.NETS.items() for r, _ in ps if r.startswith("TP"))
    def dist(X, Y, A):
        dx, dy = A[:, 3] - A[:, 1], A[:, 4] - A[:, 2]; l = dx * dx + dy * dy; l[l == 0] = 1; t = np.clip(((X[:, None] - A[:, 1]) * dx + (Y[:, None] - A[:, 2]) * dy) / l, 0, 1)
        return np.hypot(X[:, None] - A[:, 1] - t * dx, Y[:, None] - A[:, 2] - t * dy) - A[:, 5]
    def vin(X, Y, p, m):
        c = np.zeros(len(X), bool); d = np.full(len(X), 1e9); j = len(p) - 1
        for i_ in range(len(p)):
            (x1, y1), (x2, y2) = p[i_], p[j]
            if y1 != y2: c ^= ((y1 > Y) != (y2 > Y)) & (X < (x2 - x1) * (Y - y1) / (y2 - y1) + x1)
            l = (x2 - x1) ** 2 + (y2 - y1) ** 2; q = np.clip(((X - x1) * (x2 - x1) + (Y - y1) * (y2 - y1)) / l, 0, 1); d = np.minimum(d, np.hypot(X - x1 - q * (x2 - x1), Y - y1 - q * (y2 - y1))); j = i_
        return c & (d >= m)
    order = sorted(tps, key=lambda q: (q[0] in NEAR, q[1] in power.P, q[0]))
    for r, n in order:
        if r in FEST: continue
        k = ix[n]; own = S[S[:, 0] == k]; area = [p for l, p in power.P.get(n, []) if "B" in l] or [p for m, l, p in power.GND if m == n and l == "B"]
        if r in NEAR: x0, y0 = NEAR[r]; box = (x0 - 14, y0 - 14, x0 + 14, y0 + 14)
        else: box = (own[:, [1, 3]].min() - 8, own[:, [2, 4]].min() - 8, own[:, [1, 3]].max() + 8, own[:, [2, 4]].max() + 8)
        X, Y = np.meshgrid(np.arange(max(2, box[0]), min(W - 2, box[2]), .5), np.arange(max(2, box[1]), min(H - 2, box[3]), .5)); X, Y = X.ravel(), Y.ravel()
        if area and n not in ("+5V",): q = np.any([vin(X, Y, p, 1.2) for p in area], axis=0); X, Y = X[q], Y[q]
        isl = power.inside; q = np.ones(len(X), bool)
        if n != "PGND" and n not in power.P: q = ~vin(X, Y, power.G24, 0) & (True if re.fullmatch(plan.INSEL, n) else ~vin(X, Y, power.ISL, 0))
        X, Y = X[q], Y[q]
        res = [(p, pp) for m, L_ in power.P.items() if m != n for l, pp in L_ if "B" in l for p in (0,)]
        if res: q = ~np.any([vin(X, Y, pp, 0) for _, pp in res], axis=0); X, Y = X[q], Y[q]
        best = None; Q = S[(np.minimum(S[:, 1], S[:, 3]) - S[:, 5] < box[2] + 4) & (np.maximum(S[:, 1], S[:, 3]) + S[:, 5] > box[0] - 4) & (np.minimum(S[:, 2], S[:, 4]) - S[:, 5] < box[3] + 4) & (np.maximum(S[:, 2], S[:, 4]) + S[:, 5] > box[1] - 4)]
        for c in range(0, len(X), 4000):
            x, y = X[c:c + 4000], Y[c:c + 4000]; f = Q[(Q[:, 0] != k) & (Q[:, 6] != 0) & (Q[:, 6] != 1)]
            need = 1.5 if n in ("GND24", "+24V_F") else max(.25, clr[kl[k]]); ok = dist(x, y, f).min(1) >= R + need
            ok &= np.hypot(x[:, None] - T[:, 0], y[:, None] - T[:, 1]).__sub__(T[:, 2]).min(1) >= THT
            ov = S[(S[:, 0] == k) & (S[:, 6] == 9)]
            if len(ov): dv = dist(x, y, ov).min(1); ok &= dv >= R + .1
            for a, b in done.values(): ok &= np.hypot(x - a, y - b) >= PITCH
            if not ok.any(): continue
            if r in NEAR: d = np.hypot(x - x0, y - y0)
            else: d = np.minimum(dist(x, y, own[own[:, 6] >= 2]).min(1) if (own[:, 6] >= 2).any() else 99, dist(x, y, own).min(1) + 1.5)
            d = np.where(ok, d, 1e9); j = int(d.argmin())
            if best is None or d[j] < best[0]: best = (float(d[j]), float(x[j]), float(y[j]))
        if best is None: print("KEIN PLATZ", r, n); continue
        done[r] = best[1:]; print(r, n, "Lage %.1f/%.1f, Abstand zum Netz %.1f mm" % (best[1], best[2], best[0]))
    json.dump(done, open(out, "w"), indent=0); print(len(done), "von", len(tps))
def setze(src, tj, dst):
    import pcbnew, board
    B = pcbnew.LoadBoard(src); F = pcbnew.FromMM
    for r, (x, y) in json.load(open(tj)).items(): B.FindFootprintByReference(r).SetPosition(pcbnew.VECTOR2I(F(x + board.OX), F(y + board.OY)))
    q = lambda x, y: pcbnew.VECTOR2I(F(x + board.OX), F(y + board.OY)); x, y = FEST["TP901"]; N = B.FindFootprintByReference("TP901").Pads()[0].GetNet()
    v = pcbnew.PCB_VIA(B); v.SetPosition(q(x, y - 2)); v.SetWidth(F(.8)); v.SetDrill(F(.4)); v.SetNet(N); B.Add(v); t = pcbnew.PCB_TRACK(B); t.SetLayer(pcbnew.B_Cu); t.SetWidth(F(1.0)); t.SetStart(q(x, y - 2)); t.SetEnd(q(x, y)); t.SetNet(N); B.Add(t)
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("Testpunkte gesetzt")
if __name__ == "__main__": suche(*sys.argv[2:4]) if sys.argv[1] == "suche" else setze(*sys.argv[2:5])
