"""Drei Passermarken (1 mm Kupfer, 2 mm Loetstopp-Oeffnung) auf F.Cu an freie Stellen in den Ecken setzen: passer.py <board> <ziel>
Frei heisst: kein fremdes Pad, keine Leiterbahn auf F.Cu und kein Via naeher als 1,6 mm an der Mitte, ausserhalb aller Bauteilhoefe und Texte, mindestens 4 mm vom Rand, nicht unter einem Schraubenkopf."""
import sys, math, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); F, T = pcbnew.FromMM, pcbnew.ToMM; O = (40, 30)
V = lambda p: (T(p.x) - O[0], T(p.y) - O[1]); box = []; pt = []; seg = []
def bb(q, m): box.append((T(q.GetLeft()) - O[0] - m, T(q.GetTop()) - O[1] - m, T(q.GetRight()) - O[0] + m, T(q.GetBottom()) - O[1] + m))
for f in list(B.GetFootprints()):
    if f.GetReference().startswith("FID"): B.Delete(f); continue
    f.BuildCourtyardCaches(); c = f.GetCourtyard(pcbnew.F_CrtYd)
    if c.OutlineCount(): bb(c.BBox(), 1.05)
    for p in f.Pads():
        if p.IsOnLayer(pcbnew.F_Cu) or p.GetDrillSize().x: bb(p.GetBoundingBox(), 1.3)
    for g in list(f.GraphicalItems()) + [f.Reference()]:
        if g.GetLayer() == pcbnew.F_SilkS and (g.GetClass() != "PCB_FIELD" or g.IsVisible()): bb(g.GetBoundingBox(), 1.15)
for d in B.GetDrawings():
    if d.GetLayer() == pcbnew.F_SilkS: bb(d.GetBoundingBox(), 1.15)
for t in B.GetTracks():
    if t.GetClass() == "PCB_VIA": pt.append((*V(t.GetPosition()), T(t.GetWidth(pcbnew.F_Cu)) / 2))
    elif t.GetLayer() == pcbnew.F_Cu: seg.append((*V(t.GetStart()), *V(t.GetEnd()), T(t.GetWidth()) / 2))
def dseg(x, y, a, b, c, d):
    L = (c - a) ** 2 + (d - b) ** 2; u = 0 if L == 0 else max(0, min(1, ((x - a) * (c - a) + (y - b) * (d - b)) / L)); return math.hypot(x - a - u * (c - a), y - b - u * (d - b))
def ok(x, y):
    return all(not (a < x < c and b < y < d) for a, b, c, d in box) and all(math.hypot(x - a, y - b) > r + 1.25 for a, b, r in pt) and all(dseg(x, y, a, b, c, d) > w + 1.25 for a, b, c, d, w in seg)
for n, (cx, cy) in enumerate(((0, 0), (200, 0), (200, 140)), 1):
    best = None
    for i in range(16, 361):
        for k in range(16, 261):
            x, y = (i * .25, k * .25) if cx == 0 else (200 - i * .25, k * .25); y = y if cy == 0 else 140 - y; d = math.hypot(x - cx, y - cy)
            if (best is None or d < best[0]) and ok(x, y): best = (d, x, y)
    assert best, n; f = pcbnew.FootprintLoad("C:/Program Files/KiCad/10.0/share/kicad/footprints/Fiducial.pretty", "Fiducial_1mm_Mask2mm"); f.SetFPID(pcbnew.LIB_ID("Fiducial", "Fiducial_1mm_Mask2mm"))
    f.SetReference(f"FID{n}"); f.SetValue("Fiducial_1mm_Mask2mm"); f.Reference().SetVisible(False); f.Value().SetVisible(False); f.SetBoardOnly(True); f.SetExcludedFromBOM(True); f.SetExcludedFromPosFiles(True)
    f.SetPosition(pcbnew.VECTOR2I(F(best[1] + O[0]), F(best[2] + O[1]))); B.Add(f); print(f"FID{n}", [round(v, 2) for v in best])
pcbnew.SaveBoard(sys.argv[2], B)
