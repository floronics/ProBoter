"""Gepruefte Kupferfuellung uebernehmen, wenn sich nur Druck oder Text geaendert hat (KiCad-Python): fuellung_halten.py <gepruefte platine> <neue platine> <ausgabe>
KiCad fuellt benachbarte Flaechen nicht immer in derselben Reihenfolge, eine Neufuellung verschiebt sonst Kupfer ohne Anlass. Bricht ab, wenn Leitungen, Vias, Pads, Umriss oder Flaechen nicht gleich sind."""
import sys, pcbnew
alt, neu, aus = sys.argv[1:4]; A, N = pcbnew.LoadBoard(alt), pcbnew.LoadBoard(neu); o = lambda v: (v.x, v.y)
def stand(b):
    T = sorted((t.GetClass(), t.GetNetname(), o(t.GetStart()), o(t.GetEnd()), t.GetDrillValue() if t.GetClass() == "PCB_VIA" else t.GetWidth(), t.GetLayer()) for t in b.GetTracks())
    P = sorted((f.GetReference(), o(f.GetPosition()), f.GetOrientationDegrees(), f.GetLayer(), sorted((p.GetNumber(), p.GetNetname(), o(p.GetPosition()), o(p.GetSize()), o(p.GetDrillSize()), p.GetShape()) for p in f.Pads())) for f in b.GetFootprints())
    K = sorted((d.GetClass(), b.GetLayerName(d.GetLayer()), o(d.GetStart()), o(d.GetEnd())) for d in b.GetDrawings() if d.GetClass() == "PCB_SHAPE" and (d.GetLayer() == pcbnew.Edge_Cuts or d.IsOnCopperLayer()))
    return T, P, K
def flaechen(b): return {(z.GetZoneName(), z.GetNetname(), z.GetIsRuleArea(), z.GetAssignedPriority(), tuple(b.GetLayerName(l) for l in z.GetLayerSet().Seq()), tuple(o(z.Outline().CVertex(i)) for i in range(z.Outline().TotalVertices()))): z for z in b.Zones()}
for name, a, n in zip(("Leitungen und Vias", "Bauteile und Pads", "Umriss und Kupferformen"), stand(A), stand(N)):
    if a != n: raise SystemExit(f"{name} sind nicht gleich, Fuellung darf nicht uebernommen werden")
ZA, ZN = flaechen(A), flaechen(N)
if set(ZA) != set(ZN) or len(ZA) != len(list(A.Zones())): raise SystemExit("Flaechen sind nicht gleich oder nicht eindeutig")
n = 0
for k, z in ZN.items():
    if z.GetIsRuleArea(): continue
    for l in z.GetLayerSet().Seq(): z.SetFilledPolysList(l, ZA[k].GetFilledPolysList(l)); n += 1
    z.SetIsFilled(True); z.SetNeedRefill(False)
pcbnew.SaveBoard(aus, N); print(n, "Fuellungen uebernommen,", len(ZN), "Flaechen")
