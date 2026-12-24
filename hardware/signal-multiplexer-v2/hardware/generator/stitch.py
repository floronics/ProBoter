"""Stufe 5: Masse-Vias. Raster hoechstens 5 mm ueber alle Masseflaechen, dichter am Rand und entlang der 50-Ohm-Leitungen.
stitch.py suche <job.txt> <vias.json>          freie Plaetze auf allen Lagen (System-Python)
stitch.py setze <board> <vias.json> <ziel>     setzt die Vias (KiCad-Python)"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def load(job):
    """Kupfer aus dem Export von route.py: Pads als Polygone, Leitungen und Vias."""
    import numpy as np
    L = open(job).read().split("\n"); W, H = map(float, L[0].split()); nk, nn, npd, nz = map(int, L[1].split()); i = 2; K = [tuple(map(float, l.split())) for l in L[i:i + nk]]; i += nk
    N = [(l.split()[0], int(l.split()[1])) for l in L[i:i + nn]]; i += nn; P, S = [], []
    for l in L[i:i + npd]:
        w = l.split(); P.append(dict(net=int(w[0]), mask=int(w[1]), x=float(w[2]), y=float(w[3]), d=float(w[4]), hole=w[5] == "1", poly=np.array(w[7:], float).reshape(-1, 2)))
    i += npd + nz
    for l in L[i + 1:i + 1 + int(L[i])]:
        w = l.split(); n = int(w[1])
        if w[0] == "V": x, y, r, d = map(float, w[2:6]); S.append((n, x, y, x, y, r, 7, d))
        else: S.append((n, *map(float, w[4:8]), float(w[3]), 1 << int(w[2]), 0))
    return W, H, K, N, P, np.array(S)
def segd(np, x, y, A):
    dx, dy = A[:, 3] - A[:, 1], A[:, 4] - A[:, 2]; l = dx * dx + dy * dy; l = np.where(l == 0, 1, l); t = np.clip(((x - A[:, 1]) * dx + (y - A[:, 2]) * dy) / l, 0, 1); return np.hypot(x - A[:, 1] - t * dx, y - A[:, 2] - t * dy)
def suche(job, out):
    import numpy as np, power, plan, board
    W, H, K, N, P, S = load(job); names = [n for n, _ in N]; clr = np.array([K[k][1] for _, k in N] + [.25]); R = .3; res = {}; E = []   # alles als Kanten: Pads werden zu Polygonzuegen plus Innenflaeche
    inp = []
    for p in P:
        if p["hole"]: E.append((-1, p["x"], p["y"], p["x"], p["y"], p["d"] / 2 + .1, 7, 0)); continue
        q = p["poly"]; [E.append((p["net"], *q[a - 1], *q[a], 0, p["mask"], 0)) for a in range(len(q))]; inp.append(p)
        if p["d"] > 0: E.append((-2, p["x"], p["y"], p["x"], p["y"], p["d"] / 2 + .4 - .3, 7, 0))   # Loch zu Loch 0,25
    A = np.vstack([S, np.array(E, float)]); cell = {}
    for k, a in enumerate(A):
        for u in range(int((min(a[1], a[3]) - a[5] - 1) // 2), int((max(a[1], a[3]) + a[5] + 1) // 2) + 1):
            for v in range(int((min(a[2], a[4]) - a[5] - 1) // 2), int((max(a[2], a[4]) + a[5] + 1) // 2) + 1): cell.setdefault((u, v), []).append(k)
    pads = {}
    for p in inp:
        for u in range(int((p["poly"][:, 0].min() - .5) // 2), int((p["poly"][:, 0].max() + .5) // 2) + 1):
            for v in range(int((p["poly"][:, 1].min() - .5) // 2), int((p["poly"][:, 1].max() + .5) // 2) + 1): pads.setdefault((u, v), []).append(p["poly"])
    resv = [(n, pp) for n, L_ in power.P.items() for l, pp in L_ if l != "V"]; new = []
    for net in ("GND", "PGND", "GND24", *power.COOL):
        ni = names.index(net); poly = power.COOL[net][0] if net in power.COOL else next(p for n, l, p in power.GND if n == net and l == "1"); mine = [(a[1], a[2]) for a in S if a[0] == ni and a[6] == 7]; need = np.maximum(clr, max(.2, clr[ni]))
        if net == "GND24": need = np.where([n.startswith(("V24", "+24", "GND24")) for n in names] + [False], .3, 1.5)
        def free(x, y):
            if not power.inside(x, y, poly, R + .15): return False
            if board.FELD[0] - R < x < board.FELD[2] + R and board.FELD[1] - R < y < board.FELD[3] + R: return False   # Seriennummernfeld
            cx, cy = min(x, W - x), min(y, H - y)
            if cx < 3 and cy < 3 and math.hypot(3 - cx, 3 - cy) > 3 - .5 - R - .02: return False   # gerundete Plattenecke
            if net == "PGND" and math.hypot(x - power.H3R[0], y - power.H3R[1]) < power.H3R[2] + .5: return False
            if net not in power.COOL and any(power.inside(x, y, c[0], -.5) and power.inside(x, y, c[1], -.5) for c in power.COOL.values()): return False
            for n, pp in resv:
                if n != net and power.inside(x, y, pp, -.6 if net != "GND24" else -.6): return False
            c = cell.get((int(x // 2), int(y // 2)), []); 
            for q in pads.get((int(x // 2), int(y // 2)), []):
                if power.inside(x, y, [tuple(t) for t in q], 0): return False
            if c:
                B = A[c]; d = segd(np, x, y, B) - B[:, 5]; n = B[:, 0].astype(int); lim = np.where(n == ni, R + .05, np.where(n == -2, R, R + need[np.where(n < 0, -1, n)] + .005)); via = (B[:, 6] == 7) & (B[:, 7] > 0); hole = np.hypot(x - B[:, 1], y - B[:, 2]) - B[:, 7]
                if (d < lim).any() or (via & (hole < .15 + .26)).any(): return False
            return all((x - a) ** 2 + (y - b) ** 2 >= .75 ** 2 for a, b in new_n)
        new_n = []
        def near(x, y, r): return any((x - a) ** 2 + (y - b) ** 2 < r * r for a, b in mine) or any((x - a) ** 2 + (y - b) ** 2 < r * r for a, b in new_n)
        def put(x, y, reach, skip):
            if near(x, y, skip): return
            for r in np.arange(0, reach, .2):
                for w in range(max(1, int(r * 20))):
                    q = 2 * math.pi * w / max(1, int(r * 20)); a, b = round(x + r * math.cos(q), 2), round(y + r * math.sin(q), 2)
                    if free(a, b): new_n.append((a, b)); return
        if net in power.COOL:   # Drain-Kuehlflaeche: dicht an der Fahne, sonst Raster 2 mm, damit zerteilte Stuecke auf B.Cu angebunden sind
            cx, cy = power.COOL[net][2]
            for step, r, skip in ((.5, 3.6, 1.2), (1, 99, 2)):
                for i in range(-int(20 / step), int(20 / step) + 1):
                    for j in range(-int(20 / step), int(20 / step) + 1):
                        x, y = cx + i * step, cy + j * step
                        if math.hypot(i * step, j * step) < r and power.inside(x, y, poly, .5) and power.inside(x, y, power.COOL[net][1], .5): put(x, y, .3, skip)
            res[net] = new_n; print(net, "Kühl-Vias", len(new_n)); continue
        # Rand, 50-Ohm-Leitungen, Raster, dann Luecken
        if True:
            for i in range(len(poly)):
                (x1, y1), (x2, y2) = poly[i - 1], poly[i]; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
                for s in (1, -1):
                    if power.inside(x1 + ux * L / 2 - s * uy * .6, y1 + uy * L / 2 + s * ux * .6, poly, .3):
                        for j in range(int(L / 3) + 1): put(x1 + ux * j * 3 - s * uy * .7, y1 + uy * j * 3 + s * ux * .7, 1.2, 2.2)
        if net == "GND":
            for a in S:
                if a[6] == 1 and board.cls(names[int(a[0])]) in ("RF50", "ETH100"):
                    L = math.hypot(a[3] - a[1], a[4] - a[2])
                    if L < .3: continue
                    ux, uy = (a[3] - a[1]) / L, (a[4] - a[2]) / L
                    for j in range(int(L / 2.5) + 1):
                        for s in (1, -1): put(a[1] + ux * j * 2.5 - s * uy * .9, a[2] + uy * j * 2.5 + s * ux * .9, .8, 1.6)
        for step, reach, skip in ((4, 1.9, 2.6), (2, 1.5, 3.3)):
            y = min(b for _, b in poly) + 1
            while y < max(b for _, b in poly):
                x = min(a for a, _ in poly) + 1
                while x < max(a for a, _ in poly):
                    if power.inside(x, y, poly, 0): put(x, y, reach, skip)
                    x += step
                y += step
        res[net] = new_n; new += new_n; print(net, "vorhanden", len(mine), "neu", len(new_n))
    json.dump(res, open(out, "w"))
def setze(src, js, dst):
    import pcbnew, board, route
    B = pcbnew.LoadBoard(src); F = pcbnew.FromMM; inv = {v: k for k, v in route.names(B).items()}
    for n, L in json.load(open(js)).items():
        N = B.FindNet(inv[n])
        for x, y in L: v = pcbnew.PCB_VIA(B); v.SetPosition(pcbnew.VECTOR2I(F(x + board.OX), F(y + board.OY))); v.SetWidth(F(.6)); v.SetDrill(F(.3)); v.SetNet(N); B.Add(v)
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("Masse-Vias gesetzt")
if __name__ == "__main__": suche(*sys.argv[2:4]) if sys.argv[1] == "suche" else setze(*sys.argv[2:5])
