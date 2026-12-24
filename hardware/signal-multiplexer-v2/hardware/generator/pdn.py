"""Stromnachweis auf dem gefuellten Kupfer: Gleichstromfeld je Netz, Spannungsabfall, engster Querschnitt, Via-Strom.
pdn.py export <board> <cu.json>     (KiCad-Python)
pdn.py rechne <cu.json> <bericht.json>   (Python mit numpy, scipy, shapely)
Modell: Zellen 0,2 mm (Leistungsnetze 0,15 mm), L1/L4 35 um, L2/L3 15,2 um, 60 Grad C, Via-Huelse 20 um."""
import sys, json, math
RHO = 1.72e-8 * (1 + .00393 * 40); T = [35e-6, 15.2e-6, 15.2e-6, 35e-6]; Zl = [0, .2104, 1.2754, 1.5862]   # Lagenabstand JLC04161H-7628
SIG = {"K1": .0211, "K2": .0211, "K3": .0211, "K4": .0211, "K5": .0211}
def faelle():
    import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import spec
    F = []
    for c, i in (("6", 5.0), ("7", 2.0)):
        L = "AB"[int(c) - 6]; n = lambda s: f"P{L}_{s}"
        F += [(f"PSU-{L} {n('IN')}", n("IN"), i, [(f"J{c}01", "2")], [(f"F{c}01", "1")]), (f"PSU-{L} {n('F')}", n("F"), i, [(f"F{c}01", "2")], [(f"K{c}01", "1")]), (f"PSU-{L} {n('SW')}", n("SW"), i, [(f"K{c}01", "3")], [(f"Q{c}01", "2")]),
              (f"PSU-{L} {n('S')}", n("S"), i, [(f"Q{c}01", "3")], [(f"R{c}03", "1")]), (f"PSU-{L} {n('M')}", n("M"), i, [(f"R{c}03", "2")], [(f"K{c}02", "1")]), (f"PSU-{L} {n('OUT')}", n("OUT"), i, [(f"K{c}02", "4")], [(f"J{c}03", "2")]),
              (f"PSU-{L} PGND", "PGND", i, [(f"J{c}03", "1")], [(f"J{c}01", "1")])]
    F += [("LAST LD_IN", "LD_IN", 8.0, [("J801", "2")], [("F801", "1")]), ("LAST LD_F", "LD_F", 8.0, [("F801", "2")], [("K801", "14")]), ("LAST LD_OUT", "LD_OUT", 8.0, [("K801", "13")], [("J802", "2")]), ("LAST PGND", "PGND", 8.0, [("J802", "1")], [("J801", "1")]),
          ("24 V Eingang", "+24V_IN", 1.2, [("J901", "1")], [("F901", "1")]), ("24 V gefiltert", "+24V_F", 1.2, [("L901", "2")], [("U901", "1")]), ("24 V Rückleiter", "GND24", 1.2, [("U901", "2")], [("J901", "2")]),
          ("+5V zum NOT-HALT", "+5V", 1.0, [("U901", "6")], [("J902", "1")]),
          ("Spulen VCOIL, alle Relais an", "VCOIL", 0.0, [("J902", "2")], [((r, k), .0211 if r not in ("K601", "K602", "K701", "K702", "K801") else .2 if r == "K801" else .08) for r, k in spec.NETS["VCOIL"] if r[0] == "K"])]
    for i in "1234":   # Messweg Pruefspitze -> DMM-Buchse, 1 A als Rechengroesse: Abfall in mV = Widerstand in mOhm
        F += [(f"DMM P{i} HI Sammelleitung", "DMM_HI_P", 1.0, [("K504", "2")], [(f"K{i}03", "2"), (f"K{i}03", "7")]), (f"DMM P{i} LO Sammelleitung", "DMM_LO_P", 1.0, [("K504", "7")], [(f"K{i}03", "4"), (f"K{i}03", "5")]),
              (f"DMM P{i} Eingang", f"PROBE{i}", 1.0, [(f"J{i}01", "1")], [(f"K{i}01", "3")]), (f"DMM P{i} K1 nach K2", f"P{i}_A", 1.0, [(f"K{i}01", "2")], [(f"K{i}02", "3"), (f"K{i}02", "6")]), (f"DMM P{i} K2 nach K3", f"P{i}_D", 1.0, [(f"K{i}02", "4"), (f"K{i}02", "5")], [(f"K{i}0{3 if i in '12' else 6}", "3"), (f"K{i}0{3 if i in '12' else 6}", "6")])] + ([(f"DMM P{i} K_SHI/SLO nach K3", f"P{i}_E", 1.0, [(f"K{i}06", "2"), (f"K{i}06", "7")], [(f"K{i}03", "3"), (f"K{i}03", "6")])] if i in "34" else [])
    F += [("DMM HI Buchse", "DMM_HI", 1.0, [("J501", "1")], [("K504", "3")]), ("DMM LO Buchse", "DMM_LO", 1.0, [("J501", "2")], [("K504", "6")])]
    return F
def export(pf, out):
    import pcbnew; B = pcbnew.LoadBoard(pf); mm = pcbnew.ToMM; lay = [B.GetLayerID(n) for n in ("F.Cu", "In1.Cu", "In2.Cu", "B.Cu")]; D = {}
    g = lambda n: D.setdefault(n.split("/")[-1], dict(z=[], t=[], v=[], p=[]))
    chain = lambda c: [(round(mm(c.CPoint(i).x) - 40, 4), round(mm(c.CPoint(i).y) - 30, 4)) for i in range(c.PointCount())]
    for z in B.Zones():
        if z.GetIsRuleArea(): continue
        for k, l in enumerate(lay):
            if z.IsOnLayer(l) and z.HasFilledPolysForLayer(l):
                s = z.GetFilledPolysList(l)
                for i in range(s.OutlineCount()): g(z.GetNetname())["z"].append([k, chain(s.Outline(i)), [chain(s.Hole(i, h)) for h in range(s.HoleCount(i))]])
    for t in B.GetTracks():
        q = t.GetPosition()
        if t.GetClass() == "PCB_VIA": g(t.GetNetname())["v"].append([mm(q.x) - 40, mm(q.y) - 30, mm(t.GetWidth(pcbnew.F_Cu)), mm(t.GetDrillValue())])
        else: a, b = t.GetStart(), t.GetEnd(); g(t.GetNetname())["t"].append([lay.index(t.GetLayer()), mm(a.x) - 40, mm(a.y) - 30, mm(b.x) - 40, mm(b.y) - 30, mm(t.GetWidth())])
    for f in B.GetFootprints():
        for p in f.Pads():
            ks = [k for k, l in enumerate(lay) if p.IsOnLayer(l)]
            if not ks or not p.GetNetname(): continue
            s = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(s, lay[ks[0]], 0, pcbnew.FromMM(.01), pcbnew.ERROR_INSIDE); q = p.GetPosition(); g(p.GetNetname())["p"].append([f.GetReference(), p.GetNumber(), ks, chain(s.Outline(0)), mm(p.GetDrillSize().x), mm(q.x) - 40, mm(q.y) - 30])
    json.dump(D, open(out, "w")); print(len(D), "Netze exportiert")
def loese(c, name, net, I, src, dst, h):
    import numpy as np, shapely; from shapely.geometry import Polygon, LineString; from shapely.ops import unary_union; import scipy.sparse as sp, scipy.sparse.linalg as sl; from scipy.sparse.csgraph import connected_components
    geo = []
    for k in range(4):
        L = [Polygon(o, hs).buffer(0) for q, o, hs in c["z"] if q == k] + [LineString([(a, b), (x, y)]).buffer(w / 2) for q, a, b, x, y, w in c["t"] if q == k and (a, b) != (x, y)] + [Polygon(o) for r, n, ks, o, d, x, y in c["p"] if k in ks] + [shapely.Point(x, y).buffer(w / 2) for x, y, w, d in c["v"]]
        geo.append(unary_union(L))
    x0, y0, x1, y1 = unary_union(geo).bounds; nx, ny = int((x1 - x0) / h) + 2, int((y1 - y0) / h) + 2; X, Y = np.meshgrid(x0 + (np.arange(nx) + .5) * h, y0 + (np.arange(ny) + .5) * h); M = np.zeros((4, ny, nx), bool)
    for k in range(4):
        if not geo[k].is_empty: shapely.prepare(geo[k]); M[k] = shapely.contains_xy(geo[k], X.ravel(), Y.ravel()).reshape(ny, nx)
    ix = -np.ones(M.shape, int); ix[M] = np.arange(M.sum()); n = M.sum(); rs = [RHO / t for t in T]; R_, C_, G_ = [], [], []
    for k in range(4):
        for a, b in ((ix[k, :, :-1], ix[k, :, 1:]), (ix[k, :-1], ix[k, 1:])):
            m = (a >= 0) & (b >= 0); R_.append(a[m]); C_.append(b[m]); G_.append(np.full(m.sum(), 1 / rs[k]))
    vias = []
    for x, y, d in [(x, y, d) for x, y, w, d in c["v"]] + [(x, y, d) for r, nr, ks, o, d, x, y in c["p"] if d > 0]:
        cells = (X - x) ** 2 + (Y - y) ** 2 <= (d / 2 + .05) ** 2; ks = [k for k in range(4) if (ix[k][cells] >= 0).any()]
        for a, b in zip(ks, ks[1:]):
            m = cells & (ix[a] >= 0) & (ix[b] >= 0); q = m.sum()
            if q: gv = math.pi * d * 1e-3 * 20e-6 / RHO / ((Zl[b] - Zl[a]) * 1e-3); vias.append((x, y, d, a, b, ix[a][m], ix[b][m], gv / q)); R_.append(ix[a][m]); C_.append(ix[b][m]); G_.append(np.full(q, gv / q))
    r, cc, g = np.concatenate(R_), np.concatenate(C_), np.concatenate(G_); A = sp.coo_matrix((np.r_[-g, -g], (np.r_[r, cc], np.r_[cc, r])), (n, n)).tocsr(); A = A + sp.diags(-np.asarray(A.sum(1)).ravel())
    def pad(lst):
        o = np.zeros(M.shape, bool)
        for rf, nr in lst:
            for r2, n2, ks, pl, d, x, y in c["p"]:
                if (r2, n2) == (rf, nr):
                    m = shapely.contains_xy(Polygon(pl), X.ravel(), Y.ravel()).reshape(ny, nx)
                    for k in ks: o[k] |= m & M[k]
        assert o.any(), (name, lst); return ix[o]
    last = isinstance(dst[0][0], tuple); q = np.zeros(n)
    if last:   # verteilte Lasten mit festem Strom
        for p_, a_ in dst: z = pad([p_]); q[z] += a_ / len(z)
        I = float(q.sum()); s, d = pad(src), pad([p_ for p_, a_ in dst])
    else: s, d = pad(src), pad(dst)
    comp = connected_components(A, directed=False)[1]
    if comp[s[0]] != comp[d[0]]: return dict(fall=name, netz=net, strom_A=I, fehler="nicht verbunden")
    use = comp == comp[s[0]]; fix = np.zeros(n, bool); fix[s] = True; fix[d] = fix[d] | (not last); V = np.zeros(n); V[s] = 0 if last else 1; fr = np.where(use & ~fix)[0]; V[fr] = sl.spsolve(A[fr][:, fr].tocsc(), -(A[fr][:, fix.nonzero()[0]] @ V[fix]) - q[fr]); it = float((A @ V)[s].sum())
    if last: V -= V[use].min(); dV = float(V[use].max())
    else: V *= I / it; dV = I / it
    # engster Querschnitt: Scheiben gleicher Spannung, w = sqrt(I Rs A / dV) bezogen auf 35 um
    E2 = np.zeros(n)
    for k in range(4):
        for ax in (0, 1):
            a, b = (ix[k, :, :-1], ix[k, :, 1:]) if ax == 0 else (ix[k, :-1], ix[k, 1:]); m = (a >= 0) & (b >= 0); q = (V[a[m]] - V[b[m]]) ** 2 / 2; np.add.at(E2, a[m], q); np.add.at(E2, b[m], q)
    lay = np.zeros(n, int)
    for k in range(4): lay[ix[k][M[k]]] = k
    J = np.sqrt(E2) / (h * 1e-3) / np.array(rs)[lay] / 1000   # A je mm Breite
    rel = np.array([1, T[1] / T[0], T[2] / T[0], 1])[lay]; free = use & ~fix; bins = np.linspace(0, dV, 41); w = []
    for a, b in zip(bins, bins[1:]):
        m = free & (V >= a) & (V < b)
        if m.sum() > 8: P = (J[m] ** 2 * np.array(rs)[lay][m]).sum() * h * h; w.append((I * math.sqrt((rel[m]).sum() * h * h * rs[0] / max(P, 1e-30)), a))
    wm = min(w)[0] if w else None; iv = max((abs((V[a] - V[b]).sum() * g_) for x, y, d_, k, l, a, b, g_ in vias), default=0); hot = np.where(free)[0]; hk = hot[np.argsort(-J[hot])[:max(1, int(len(hot) * .001))]]; pos = np.zeros((n, 2)); pos[ix[M]] = np.stack([np.broadcast_to(X, M.shape)[M], np.broadcast_to(Y, M.shape)[M]], 1)
    dT = (I / (.048 * (wm * 35e-3 / 6.4516e-4) ** .725)) ** (1 / .44) if wm else None   # IPC-2221, aussen, ein Leiter
    return dict(fall=name, netz=net, strom_A=I, abfall_mV=round(dV * 1000, 2), widerstand_mOhm=round(dV / I * 1000, 3), engste_breite_mm=round(wm, 2) if wm else None, erwaermung_IPC2221_K=round(dT, 1) if dT else None, stromdichte_max_A_mm=round(float(J[hk].min()), 2), max_bei=[round(float(v), 1) for v in pos[hk[0]]], max_via_strom_A=round(float(iv), 2), vias=len(c["v"]))
def _one(a): return loese(*a)
def rechne(src, out):
    from concurrent.futures import ProcessPoolExecutor
    D = json.load(open(src)); F = [(D[f[1]], *f, .25 if f[1] in ("PGND", "+5V", "GND24") else .15) for f in faelle()]
    with ProcessPoolExecutor(6) as p: R = list(p.map(_one, F))
    json.dump(R, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    w = {r["fall"]: r.get("widerstand_mOhm", 1e9) for r in R}
    for i in "1234":
        for s in ("HI", "LO"):
            m = sum(w[k] for k in (f"DMM P{i} Eingang", f"DMM P{i} K1 nach K2", f"DMM P{i} K2 nach K3", *([f"DMM P{i} K_SHI/SLO nach K3"] if str(i) in "34" else []), f"DMM P{i} {s} Sammelleitung", f"DMM {s} Buchse")); print(f"Weg Prüfspitze {i} -> DMM {s}: {m:.0f} mOhm bei 60 °C, {m / (1 + .00393 * 40) * (1 + .00393 * 5):.0f} mOhm bei 25 °C (Grenze 150)")
    for r in R: print(" | ".join(f"{k}={v}" for k, v in r.items() if k != "netz"))
if __name__ == "__main__": (export if sys.argv[1] == "export" else rechne)(sys.argv[2], sys.argv[3])
