"""LAN_RXC_P weiter weg von LAN_RXC_N: umbau_rxc.py <angenommene platine> <ausgabe>   (KiCad-Python)
check_pair_geometry.py meldete 0,79 mm mit 0,56 mm Abstand (Grenze der Kopplung 0,60 mm). C1206 rueckt 0,06 mm nach links, der senkrechte Teil von RXC_P 0,07 mm."""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); X0, Y0 = 40, 30; V = lambda x, y: pcbnew.VECTOR2I(pcbnew.FromMM(round(x + X0, 6)), pcbnew.FromMM(round(y + Y0, 6))); r = lambda p: (round(pcbnew.ToMM(p.x) - X0, 3), round(pcbnew.ToMM(p.y) - Y0, 3))
WEG = [("LAN_RXC_P", (173.0, 93.8), (173.85, 93.8)), ("LAN_RXC_P", (173.85, 93.8), (174.3, 93.35)), ("LAN_RXC_P", (174.3, 93.35), (174.3, 91.735)), ("LAN_RXC_P", (174.3, 91.735), (175.075, 90.96)),
       ("+3V3_LAN", (172.935, 92.765), (173.53, 92.765)), ("GND", (173.53, 91.215), (174.3, 90.445)), ("GND", (174.3, 90.445), (174.3, 89.69))]
NEU = [("LAN_RXC_P", .21, [(173.0, 93.8), (173.78, 93.8), (174.23, 93.35), (174.23, 91.805), (175.075, 90.96)]), ("+3V3_LAN", .25, [(172.935, 92.765), (173.47, 92.765)]), ("GND", .2, [(173.47, 91.215), (174.3, 90.385), (174.3, 89.69)])]
netz = {}; da = set()
for t in list(B.GetTracks()):
    if t.GetClass() == "PCB_VIA": continue
    k = (t.GetNetname().split("/")[-1], *sorted((r(t.GetStart()), r(t.GetEnd()))))
    for i, (n, a, b) in enumerate(WEG):
        if k == (n, *sorted((a, b))): netz[n] = t.GetNet(); B.Delete(t); da.add(i); break
assert len(da) == len(WEG), [WEG[i] for i in range(len(WEG)) if i not in da]
B.FindFootprintByReference("C1206").SetPosition(V(173.47, 91.99))
for n, w, P in NEU:
    for a, b in zip(P, P[1:]):
        t = pcbnew.PCB_TRACK(B); t.SetStart(V(*a)); t.SetEnd(V(*b)); t.SetWidth(pcbnew.FromMM(w)); t.SetLayer(pcbnew.F_Cu); t.SetNet(netz[n]); B.Add(t)
pcbnew.SaveBoard(sys.argv[2], B); print("ok", len(da), "entfernt")
