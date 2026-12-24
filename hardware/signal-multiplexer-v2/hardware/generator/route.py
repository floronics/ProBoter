"""Bruecke zwischen KiCad und router.exe.
route.py export <board> <job.txt> [stufe]   schreibt Pads, Netze, Flaechen und feste Leiterbahnen
route.py import <board> <ergebnis.txt> <ziel>  uebernimmt Leiterbahnen und Vias
Koordinaten: mm, Ursprung = linke obere Ecke der Platine, y nach unten."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew, spec, board, plan
FMM, TMM = pcbnew.FromMM, pcbnew.ToMM; LAY = [pcbnew.F_Cu, pcbnew.In2_Cu, pcbnew.B_Cu]; OX, OY = board.OX, board.OY
def names(B):
    P = {(f.GetReference(), p.GetNumber()): p.GetNetname() for f in B.GetFootprints() for p in f.Pads()}
    return {P[ps[0]]: n for n, ps in spec.NETS.items() if ps[0] in P}
def poly(p, l):
    s = p.GetEffectivePolygon(l, pcbnew.ERROR_OUTSIDE) if hasattr(p, "GetEffectivePolygon") else None
    o = s.Outline(0); return [(TMM(o.CPoint(i).x) - OX, TMM(o.CPoint(i).y) - OY) for i in range(o.PointCount())]
def export(pf, out, stage):
    B = pcbnew.LoadBoard(pf); nm = names(B); cfg = plan.stage(stage); nets = list(spec.NETS); ix = {n: i for i, n in enumerate(nets)}
    K = plan.WIDTHS; kix = {k: i for i, k in enumerate(K)}; L = [f"{board.W} {board.H}", None]
    fixed = []
    for t in B.GetTracks():
        n = nm.get(t.GetNetname())
        if n is None: continue
        if t.GetClass() == "PCB_VIA": q = t.GetPosition(); fixed.append((n, f"V {ix[n]} {TMM(q.x)-OX:.4f} {TMM(q.y)-OY:.4f} {TMM(t.GetWidth(pcbnew.F_Cu))/2:.3f} {TMM(t.GetDrillValue())/2:.3f}"))
        else:
            a, b = t.GetStart(), t.GetEnd(); l = LAY.index(t.GetLayer()) if t.GetLayer() in LAY else None
            if l is not None: fixed.append((n, f"S {ix[n]} {l} {TMM(t.GetWidth())/2:.4f} {TMM(a.x)-OX:.4f} {TMM(a.y)-OY:.4f} {TMM(b.x)-OX:.4f} {TMM(b.y)-OY:.4f}"))
    done = {n for n, _ in fixed}; N = []
    for n in nets:
        c = cfg(n); k, mask, plane, prio = c if c else (plan.width(n), 5, 0, -1)
        if n in done and k == "RF": prio = -1
        N.append(f"{n} {kix[k]} {mask} {plane and ix[n]+1} {prio}")
    P = []
    for f in B.GetFootprints():
        for p in f.Pads():
            q = p.GetPosition(); d = TMM(max(p.GetDrillSize().x, p.GetDrillSize().y)) if p.GetDrillSize().x else 0; cu = [i for i, l in enumerate(LAY) if p.IsOnLayer(l)]
            if TMM(q.y) - OY > board.H + 5: continue
            hole = p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH; n = ix.get(nm.get(p.GetNetname()), -1)
            if hole: P.append(f"-1 7 {TMM(q.x)-OX:.4f} {TMM(q.y)-OY:.4f} {d:.4f} 1 0"); continue
            if not cu: continue
            pts = poly(p, LAY[cu[0]]); P.append(f"{n} {sum(1 << i for i in cu)} {TMM(q.x)-OX:.4f} {TMM(q.y)-OY:.4f} {d:.4f} 0 {len(pts)} " + " ".join(f"{a:.4f} {b:.4f}" for a, b in pts))
    Z = []
    for kind, n, mask, pts in plan.zones(stage): Z.append(f"{kind} {ix[n] if n else -1} {mask} {len(pts)} " + " ".join(f"{a} {b}" for a, b in pts))
    L[1] = f"{len(K)} {len(N)} {len(P)} {len(Z)}"
    L += [f"{w/2} {c}" for w, c in K.values()] + N + P + Z + [str(len(fixed))] + [s for _, s in fixed]
    open(out, "w", newline="\n").write("\n".join(L) + "\n"); print("export:", len(N), "Netze,", len(P), "Pads,", len(Z), "Flächen,", len(fixed), "feste Teile")
def imp(pf, res, dst):
    B = pcbnew.LoadBoard(pf); inv = {v: k for k, v in names(B).items()}; N = None; bad = []
    for ln in open(res):
        w = ln.split()
        if w[0] == "N":
            N = B.FindNet(inv[w[1]]); nn = w[1]
            if int(w[2]) or int(w[3]): bad.append(nn)
        elif w[0] == "S":
            t = pcbnew.PCB_TRACK(B); t.SetLayer(LAY[int(w[1])]); t.SetWidth(FMM(float(w[2]))); a = [float(v) for v in w[3:7]]; t.SetStart(pcbnew.VECTOR2I(FMM(a[0]+OX), FMM(a[1]+OY))); t.SetEnd(pcbnew.VECTOR2I(FMM(a[2]+OX), FMM(a[3]+OY))); t.SetNet(N); B.Add(t)
        elif w[0] == "V":
            v = pcbnew.PCB_VIA(B); v.SetPosition(pcbnew.VECTOR2I(FMM(float(w[1])+OX), FMM(float(w[2])+OY))); v.SetWidth(FMM(.6)); v.SetDrill(FMM(.3)); v.SetNet(N); B.Add(v)
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("import nach", dst, "| offen oder mit Konflikt:", bad)
def edit(pf, res, dst):
    """Ergebnis von finish.exe uebernehmen: D <nr> loeschen, V <nr> x y Via verschieben, S netz lage breite x0 y0 x1 y1 neu"""
    B = pcbnew.LoadBoard(pf); nm = names(B); inv = {v: k for k, v in nm.items()}; nets = list(spec.NETS); T = [t for t in B.GetTracks() if t.GetNetname() in nm and (t.GetClass() == "PCB_VIA" or t.GetLayer() in LAY)]; k = [0, 0, 0]
    V2 = lambda x, y: pcbnew.VECTOR2I(FMM(float(x) + OX), FMM(float(y) + OY))
    for ln in open(res):
        w = ln.split()
        if w[0] == "D": B.Delete(T[int(w[1])]); k[0] += 1
        elif w[0] == "V": T[int(w[1])].SetPosition(V2(w[2], w[3])); k[1] += 1
        else: t = pcbnew.PCB_TRACK(B); t.SetLayer(LAY[int(w[2])]); t.SetWidth(FMM(float(w[3]))); t.SetStart(V2(w[4], w[5])); t.SetEnd(V2(w[6], w[7])); t.SetNet(B.FindNet(inv[nets[int(w[1])]])); B.Add(t); k[2] += 1
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("Nacharbeit: %d Stücke entfernt, %d Vias verschoben, %d Stücke neu" % tuple(k))
def loesche(pf, nets, dst):
    """Leitungen und Vias der genannten Netze entfernen (geskriptete und Leistungs-Vias bleiben), damit sie neu verlegt werden"""
    B = pcbnew.LoadBoard(pf); nm = names(B); k = 0
    for t in list(B.GetTracks()):
        if nm.get(t.GetNetname()) in nets and not t.IsLocked(): B.Delete(t); k += 1
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print(k, "Stücke entfernt")
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "export": export(a[2], a[3], a[4] if len(a) > 4 else "2")
    elif a[1] == "loesche": loesche(a[2], set(a[3].split(",")), a[4])
    elif a[1] == "edit": edit(a[2], a[3], a[4])
    else: imp(a[2], a[3], a[4])
