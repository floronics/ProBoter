"""Umbau fuer R-05 bis R-11 auf der gerouteten Platine (Lastpfad, LAN-Schutz, C1001, C910, R611, R711). KiCad-Python.
umbau_last_lan.py weg <board> <ziel>      Flaechen, alte Leitungen, Vias und die Teile mit neuem Footprint entfernen
umbau_last_lan.py neu <board> <ziel>      Leitungen und Vias nach sync.py setzen
Dazwischen: sync.py mit den Lagen aus LAGE (umbau_last_lan.py lage gibt sie aus). Danach power.py vias:LD_IN,LD_F,LD_OUT."""
import sys, math
TAUSCH = ("K801", "J801", "J802", "R611", "R711")
LAGE = ["K801=112.1,85.5,270", "J801=108.6,123.75,180", "J802=118.0,134.6,90", "F801>100.6,117.4,90", "D801>108.55,117.4,0", "JP801>101.05,85.5,90", "R802>98.9,85.5,90",
        "D803>100.2,90.2,180", "D802>98.55,93.1,270", "R801>100.95,93.28,180", "R611=14.45,66.594,0", "R711=61.45,66.594,0", "C1001>194.0,75.7,180", "C910>140.2,134.025,90",
        "C1214>175.85,90.96,0", "C1213>175.85,92.56,0", "R1205>175.895,94.16,0", "C1206>173.47,91.99,90", "R1202>173.53,88.94,90", "R1204>177.1,98.75,90",
        "D1201=178.0,94.8,270", "D1202=178.0,96.41,270", "D1203=178.0,91.31,270", "D1204=178.0,92.91,270"]
if sys.argv[1] == "lage": print(" ".join(LAGE)); sys.exit()
import pcbnew
B = pcbnew.LoadBoard(sys.argv[2]); F, T = pcbnew.FromMM, pcbnew.ToMM; mm = lambda p: (T(p.x) - 40, T(p.y) - 30); P = lambda x, y: pcbnew.VECTOR2I(F(x + 40), F(y + 30)); LY = {"F": pcbnew.F_Cu, "3": pcbnew.In2_Cu, "B": pcbnew.B_Cu}
kurz = lambda t: t.GetNetname().split("/")[-1]; LAST = (95.4, 87.0, 123.5, 139.4)
inn = lambda p, r: r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]
gleich = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1]) < .02
VIAWEG = [("GND", 103.5, 83.7), ("LAN_RCT", 177.03, 93.47), ("LAN_RCT", 177.03, 90.05), ("GND", 174.31, 90.86), ("GND", 178.0, 97.15), ("LAN_TX_P", 177.2, 97.05), ("GND", 176.4, 97.05), ("GND", 173.65, 87.6), ("GND", 99.5, 83.5), ("GND", 178.95, 94.13), ("GND", 105.6, 65.8),
    ("GND", 62.69, 64.73), ("PA_S", 14.71, 65.19), ("PB_S", 62.01, 65.49), ("DRV_K506", 96.2, 63.9), ("DRV_K506", 100.3, 63.9)]
# Einzelne Leitungen, die entfallen: Netz, Anfang, Ende
LEITWEG = [("GND", (99.5, 84.67), (99.5, 83.5)), ("GND", (173.65, 88.38), (173.65, 87.6)), ("GND", (196.95, 75.7), (196.1, 75.7)), ("GND", (140.2, 136.38), (140.2, 137.2)), ("+3V3_LAN", (174.2, 99.57), (177.2, 99.57)), ("+3V3_LAN", (171.61, 93.3), (172.63, 93.3)),
    ("VSYS", (195.05, 75.7), (195.06, 78.78)), ("VSYS", (195.05, 72.9), (195.05, 75.7)), ("VCOIL", (140.2, 134.82), (140.69, 135.31)), ("VCOIL", (140.69, 135.31), (141.2, 134.8)),
    ("PA_S", (17.36, 67.85), (15.91, 66.4)), ("PA_S", (15.91, 66.4), (14.71, 65.19)), ("PA_S", (20.86, 67.85), (17.36, 67.85)), ("PA_S", (14.71, 65.19), (14.71, 62.39)), ("PA_S", (14.71, 65.19), (11.22, 65.19)), ("PA_S", (11.22, 65.19), (9.48, 63.45)),
    ("PA_12V", (12.19, 66.4), (12.99, 66.4)), ("PA_12V", (11.1, 67.49), (12.19, 66.4)), ("PA_12V", (12.02, 65.43), (12.99, 66.4)), ("PA_12V", (12.02, 63.45), (12.02, 65.43)),
    ("PB_S", (64.7, 66.4), (62.91, 66.4)), ("PB_S", (66.74, 68.44), (64.7, 66.4)), ("PB_S", (62.91, 66.4), (62.01, 65.49)), ("PB_S", (62.01, 65.49), (62.01, 62.61)), ("PB_S", (62.01, 65.49), (58.52, 65.49)), ("PB_S", (58.52, 65.49), (56.48, 63.45)),
    ("PB_12V", (59.02, 63.45), (59.02, 65.43)), ("PB_12V", (59.42, 65.83), (58.99, 66.26)), ("PB_12V", (59.02, 65.43), (59.99, 66.4)), ("PB_12V", (58.99, 66.26), (58.99, 66.59)),
    ("DRV_K506", (106.7, 63.62), (107.05, 63.97)), ("DRV_K506", (100.3, 63.9), (100.58, 63.62)), ("DRV_K506", (100.58, 63.62), (106.7, 63.62)), ("DRV_K506", (96.2, 63.9), (100.3, 63.9)), ("DRV_K506", (95.7, 63.4), (96.2, 63.9)),
    ("DRV_K801", (104.7, 67.75), (105.95, 66.5)), ("DRV_K801", (105.95, 66.5), (107.05, 66.5))]
def weg():
    for z in list(B.Zones()): B.Delete(z)
    for r in TAUSCH: B.Delete(B.FindFootprintByReference(r))
    n = 0; da = set()
    for t in list(B.GetTracks()):
        k, a, b = kurz(t), mm(t.GetStart()), mm(t.GetEnd()); via = t.GetClass() == "PCB_VIA"; w = False
        for i, (n_, p, q) in enumerate(LEITWEG):
            if not via and k == n_ and gleich(a, p) and gleich(b, q): w = True; da.add(i)
        if k in ("LD_IN", "LD_F", "LD_OUT"): w = True
        elif k in ("PGND", "VCOIL", "DRV_K801") and (inn(a, LAST) or inn(b, LAST)) : w = True
        elif k in ("Net-(D802-K)", "Net-(D802-A)"): w = True
        elif via and any(k == n_ and gleich(a, (x, y)) for n_, x, y in VIAWEG): w = True
        elif not via and k == "GND" and gleich(a, (103.5, 84.85)): w = True
        elif not via and k == "LAN_RCT" and (t.GetLayer() == pcbnew.B_Cu or gleich(b, (177.03, 93.47)) or gleich(a, (177.03, 90.05))): w = True
        elif not via and k == "LAN_RXC_P" and max(a[0], b[0]) > 173.05: w = True
        elif not via and k == "LAN_RXC_N" and max(a[0], b[0]) > 174: w = True
        elif not via and k in ("LAN_RX_P", "LAN_RX_N") and min(a[0], b[0]) < 178.5: w = True
        elif not via and k == "LAN_TX_P" and (t.GetLayer() == pcbnew.B_Cu or gleich(a, (177.2, 97.05)) or gleich(a, (173.37, 95.43))): w = True
        elif not via and k == "LAN_TX_N" and gleich(a, (174.2, 95.79)) and gleich(b, (179.71, 95.79)): w = True
        elif not via and k == "+3V3_LAN" and (gleich(a, (173.25, 92.68)) or gleich(b, (173.25, 92.68))): w = True
        elif not via and k == "GND" and gleich(a, (173.65, 91.53)): w = True
        elif not via and k == "Net-(U1201-EXRES1)" and (gleich(a, (173.65, 90.03)) or gleich(a, (172.66, 91.01))): w = True
        if w: B.Delete(t); n += 1
    fehlt = [LEITWEG[i] for i in range(len(LEITWEG)) if i not in da]; assert not fehlt, fehlt
    print("entfernt", n, "Leitungen und Vias")
# Netz, Lage, Breite, Weg
NEU = [("DRV_K801", "F", .25, [(104.7, 67.755), (104.7, 85.74), (107.0, 88.04)]), ("DRV_K801", "F", .25, [(107.0, 88.04), (104.84, 90.2), (101.85, 90.2)]),
       ("VCOIL", "3", .4, [(102.9, 93.28), (117.2, 93.28), (127.7, 93.28)]), ("VCOIL", "3", .4, [(117.2, 93.28), (117.2, 88.04)]), ("VCOIL", "F", .4, [(101.78, 93.28), (102.9, 93.28)]),
       ("Net-(D802-K)", "F", .25, [(98.55, 90.2), (98.55, 92.31)]), ("Net-(D802-A)", "F", .25, [(98.55, 93.89), (99.16, 93.28), (100.12, 93.28)]),
       ("GND", "F", .25, [(101.05, 84.85), (101.05, 83.7)]), ("GND", "F", .25, [(98.9, 84.675), (98.9, 83.5)]), ("PGND", "F", .4, [(101.05, 86.15), (101.05, 87.5)]), ("PGND", "F", .4, [(98.9, 86.325), (98.9, 87.5)]), ("PGND", "B", .4, [(108.0, 95.0), (108.0, 96.1)]),
       ("LAN_RXC_P", "F", .21, [(173.0, 93.8), (173.78, 93.8), (174.23, 93.35), (174.23, 91.805), (175.075, 90.96)]), ("LAN_RXC_P", "F", .21, [(175.075, 90.96), (175.075, 90.36), (176.075, 89.36)]),
       ("LAN_RXC_N", "F", .21, [(173.15, 94.16), (175.07, 94.16), (175.07, 92.56)]),
       ("LAN_RX_P", "F", .21, [(176.62, 90.96), (178.0, 90.96), (178.57, 90.39), (181.39, 90.39)]), ("LAN_RX_N", "F", .21, [(176.62, 92.56), (178.0, 92.56), (179.76, 92.56)]),
       ("LAN_TX_P", "F", .21, [(173.37, 95.43), (178.0, 95.43), (178.95, 95.43)]), ("LAN_TX_P", "F", .21, [(178.0, 95.43), (178.0, 95.15)]), ("LAN_TX_N", "F", .21, [(174.2, 95.79), (178.0, 95.79), (179.71, 95.79)]), ("LAN_TX_N", "F", .21, [(178.0, 95.79), (178.0, 96.06)]),
       ("LAN_TX_P", "B", .21, [(178.95, 94.95), (177.1, 96.8), (177.1, 97.15)]), ("LAN_TX_P", "F", .21, [(177.1, 97.15), (177.1, 97.925)]), ("+3V3_LAN", "F", .25, [(174.2, 99.575), (177.1, 99.575)]),
       ("LAN_RCT", "F", .2, [(176.72, 94.16), (175.99, 93.43)]), ("LAN_RCT", "F", .2, [(177.62, 87.76), (177.62, 86.7)]), ("LAN_RCT", "B", .2, [(177.62, 86.7), (176.5, 87.82), (176.5, 92.92), (183.2, 92.92)]), ("LAN_RCT", "B", .2, [(175.99, 93.43), (176.5, 92.92)]),
       ("+3V3_LAN", "F", .25, [(171.6125, 93.3), (172.4, 93.3), (172.935, 92.765), (173.47, 92.765)]), ("Net-(U1201-EXRES1)", "F", .2, [(173.53, 89.765), (172.66, 90.635), (172.66, 92.3)]),
       ("GND", "F", .2, [(173.47, 91.215), (174.3, 90.385), (174.3, 89.69)]), ("GND", "F", .25, [(174.3, 89.69), (174.6, 89.39)]), ("GND", "F", .25, [(173.53, 88.115), (173.53, 87.35)]),
       ("GND", "F", .25, [(178.0, 91.66), (178.95, 91.66)]), ("GND", "F", .25, [(178.0, 93.26), (178.9, 94.16)]), ("GND", "F", .25, [(178.0, 93.26), (178.0, 94.45)]), ("GND", "F", .25, [(178.0, 96.76), (178.75, 96.76)]),
       # R-10: C1001 und C910 mindestens 5 mm vom Rand
       ("VSYS", "F", .4, [(195.05, 72.9), (195.06, 78.78)]), ("VCOIL", "F", .4, [(140.2, 134.8), (141.2, 134.8)]),
       # R-06: Gate-Widerstaende R611 und R711 im Gehaeuse 1210
       ("PA_S", "F", .25, [(20.8625, 67.85), (17.1685, 67.85), (15.9125, 66.594), (14.7062, 65.3877)]), ("PA_S", "B", .25, [(14.7062, 65.3877), (14.7062, 62.3938)]), ("PA_S", "3", .25, [(14.7062, 65.3877), (11.4177, 65.3877), (9.48, 63.45)]),
       ("PA_12V", "F", .2, [(12.02, 63.45), (12.02, 65.6265), (12.9875, 66.594)]), ("PA_12V", "F", .2, [(12.9875, 66.594), (11.9935, 66.594), (11.1, 67.4875)]),
       ("PB_S", "F", .25, [(66.7375, 68.4375), (64.894, 66.594), (62.9125, 66.594), (62.0062, 65.6877)]), ("PB_S", "B", .25, [(62.0062, 65.6877), (62.0062, 62.6063)]), ("PB_S", "3", .25, [(62.0062, 65.6877), (58.7177, 65.6877), (56.48, 63.45)]),
       ("PB_12V", "F", .2, [(59.02, 63.45), (59.02, 65.6265), (59.9875, 66.594)]), ("PB_12V", "F", .2, [(58.9937, 66.594), (59.9875, 66.594)]),
       # R-05: K801 an fuenf Ausgaengen von U1106, K506 an Pin 15 (REVIEW-SCH-02 F1)
       ("DRV_K506", "3", .25, [(95.7, 63.4), (96.265, 63.965)]), ("DRV_K506", "F", .25, [(96.265, 63.965), (97.75, 63.965)]),
       ("DRV_K801", "F", .25, [(107.05, 63.965), (104.9, 63.965)]), ("DRV_K801", "3", .25, [(104.9, 63.965), (104.9, 65.7)]), ("DRV_K801", "F", .25, [(104.9, 65.7), (104.9, 66.505)]),
       ("DRV_K801", "F", .25, [(97.75, 65.235), (97.75, 66.505)]), ("DRV_K801", "F", .25, [(97.75, 66.505), (104.9, 66.505), (105.95, 66.505), (107.05, 66.505)]), ("DRV_K801", "F", .25, [(105.95, 66.505), (104.7, 67.755)])]
VIAS = [("VCOIL", 102.9, 93.28), ("GND", 101.05, 83.7), ("GND", 98.9, 83.5), ("PGND", 101.05, 87.5), ("PGND", 98.9, 87.5), ("LAN_RCT", 175.99, 93.43), ("LAN_RCT", 177.62, 86.7), ("LAN_TX_P", 177.1, 97.15), ("GND", 174.6, 89.39), ("GND", 178.95, 91.66), ("GND", 178.9, 94.16), ("GND", 178.75, 96.76), ("GND", 176.25, 97.05), ("GND", 173.53, 87.35), ("GND", 62.75, 64.6),
        ("PA_S", 14.7062, 65.3877), ("PB_S", 62.0062, 65.6877), ("DRV_K506", 96.265, 63.965), ("DRV_K801", 104.9, 63.965), ("DRV_K801", 104.9, 65.7), ("GND", 103.3, 65.7)]
def neu():
    netz = {}; [netz.setdefault(n.GetNetname().split("/")[-1], n) for n in B.GetNetsByName().values() if n.GetNetname()]
    def via(n, x, y): v = pcbnew.PCB_VIA(B); v.SetPosition(P(x, y)); v.SetWidth(F(.6)); v.SetDrill(F(.3)); v.SetNet(netz[n]); B.Add(v)
    for t in [t for t in B.GetTracks() if kurz(t) == "DRV_K801" and t.GetClass() != "PCB_VIA" and gleich(mm(t.GetEnd()), (104.7, 67.75)) and mm(t.GetStart())[1] > 70]: B.Delete(t)
    for n, l, b, w in NEU:
        for a, c in zip(w, w[1:]):
            d = math.degrees(math.atan2(c[1] - a[1], c[0] - a[0])) % 45; assert min(d, 45 - d) < .6, (n, a, c); t = pcbnew.PCB_TRACK(B); t.SetStart(P(*a)); t.SetEnd(P(*c)); t.SetWidth(F(b)); t.SetLayer(LY[l]); t.SetNet(netz[n]); B.Add(t)
    for v in VIAS: via(*v)
    import power   # PGND-Vias im Lastbereich: Raster, frei von Pads, Leitungen und den Flaechen des Lastpfads
    hind = [(p, None) for f in B.GetFootprints() for p in f.Pads()] + [(t, None) for t in B.GetTracks()]; LD = [q for n in ("LD_IN", "LD_F", "LD_OUT") for _, q in power.P[n]]; m = 0
    boxen = [(o, o.GetBoundingBox()) for o, _ in hind]
    def frei(x, y):
        if any(power.inside(x, y, q, -9) or min(abstand(x, y, q)) < .8 for q in LD): return False
        c = pcbnew.SHAPE_CIRCLE(P(x, y), F(.3)); r = F(1.2); p = P(x, y)
        for o, b in boxen:
            if not (b.GetLeft() - r < p.x < b.GetRight() + r and b.GetTop() - r < p.y < b.GetBottom() + r): continue
            for l in LY.values():
                if o.IsOnLayer(l) and o.GetEffectiveShape(l).Collide(c, F(.35)): return False
        return True
    def abstand(x, y, q):
        for i in range(len(q)):
            (x1, y1), (x2, y2) = q[i], q[i - 1]; L = (x2 - x1) ** 2 + (y2 - y1) ** 2; s = max(0, min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / L)); yield math.hypot(x - x1 - s * (x2 - x1), y - y1 - s * (y2 - y1))
    y = 87.7
    while y < 139.3:
        x = 96.1
        while x < 123.2:
            for dx, dy in ((0, 0), (.6, 0), (0, .6), (-.6, 0), (0, -.6)):
                if 95.6 < x + dx < 122.9 and 87.6 < y + dy < 138.9 and frei(x + dx, y + dy): via("PGND", x + dx, y + dy); m += 1; break
            x += 2.9
        y += 3.0
    print("neu:", len(NEU), "Zuege,", len(VIAS), "Vias,", m, "PGND-Vias")
{"weg": weg, "neu": neu}[sys.argv[1]](); B.SetFileName(sys.argv[3]); pcbnew.SaveBoard(sys.argv[3], B)
