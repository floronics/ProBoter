"""Vias, deren Bohrung in eine Pastenoeffnung ragt oder naeher als 0,12 mm daran liegt (Lot laeuft ab): via_paste.py <board>   (KiCad-Python). Alle Netze, beide Seiten. Exit 1 bei Fund."""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); T = pcbnew.ToMM; F = pcbnew.FromMM; n = 0; R = F(.12); P = []
for f in B.GetFootprints():
    for p in f.Pads():
        for pl, cl in ((pcbnew.F_Paste, pcbnew.F_Cu), (pcbnew.B_Paste, pcbnew.B_Cu)):
            if p.IsOnLayer(pl) and p.IsOnLayer(cl): P.append((f.GetReference() + "." + p.GetNumber(), p, p.GetEffectiveShape(cl), p.GetBoundingBox()))
V = [v for v in B.GetTracks() if v.GetClass() == "PCB_VIA"]
for v in V:
    c, r = v.GetPosition(), v.GetDrillValue() // 2
    for name, p, s, bb in P:
        if not bb.GetInflated(r + R).Contains(c): continue
        lo, hi = -1, F(1)   # Abstand Bohrungsmitte zur Padflaeche
        d = 0 if s.Collide(c, 0) else next((k * 10000 for k in range(1, 60) if s.Collide(c, k * 10000)), 600000)
        if d < r + R: n += 1; print(f"{name:9} Via {v.GetNetname():10} {T(c.x)-40:8.3f} {T(c.y)-30:8.3f}  Bohrungsrand {T(d - r):+.2f} mm")
print(len(V), "Vias,", len(P), "Pastenpads,", n, "zu nah"); sys.exit(1 if n else 0)
