"""Leistungskupfer: Flaechen je Netz, Masseflaechen, Via-Felder. Koordinaten in mm ab linker oberer Ecke.
Aufruf (KiCad-Python): power.py <board> <ziel> [zonen|vias|alles|fuellen:NAME,NAME]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def rect(a, b, c, d): return [(a, b), (c, b), (c, d), (a, d)]
# Kanal A, Kanal B = +47 mm. Netz -> [(Lagen, Polygon)]; F = F.Cu, B = B.Cu, 3 = In2.Cu
OUTF = [(40.6, 91.2), (48.0, 91.2), (48.0, 137.8), (42.2, 137.8), (42.2, 114.4), (40.2, 114.4), (40.2, 102.0), (40.6, 102.0)]
A = {
 "IN": [("FB", rect(17.6, 118.2, 23.4, 130.6))],
 "F": [("FB", [(3.2, 104.6), (9.4, 104.6), (9.4, 101.2), (14.6, 101.2), (14.6, 104.6), (23.0, 104.6), (23.0, 109.0), (30.2, 109.0), (30.2, 137.6), (25.4, 137.6), (25.4, 116.6), (17.6, 116.6), (17.6, 110.2), (11.2, 110.2), (11.2, 123.0), (3.2, 123.0)])],
 "SW": [("FB", [(5.6, 70.9), (16.9, 70.9), (16.9, 82.6), (21.2, 82.6), (21.2, 91.4), (15.2, 91.4), (15.2, 86.0), (8.6, 86.0), (5.6, 83.0)])],
 "S": [("F", rect(18.6, 71.3, 26.1, 74.9)), ("F", rect(23.2, 102.4, 27.6, 107.0)), ("B", [(18.6, 71.3), (26.1, 71.3), (26.1, 74.9), (27.6, 74.9), (27.6, 107.0), (23.2, 107.0), (23.2, 74.9), (18.6, 74.9)]), ("V", rect(18.6, 71.3, 26.1, 74.9)), ("V", rect(23.2, 102.4, 27.6, 107.0))],
 "M": [("FB", [(30.4, 71.3), (39.6, 71.3), (39.6, 84.0), (39.2, 84.0), (39.2, 114.2), (33.2, 114.2), (33.2, 78.4), (30.4, 76.0)])],
 "OUT": [("F", OUTF), ("B", [(44.6, 78.4), (48.0, 78.4)] + OUTF[2:] + [(40.6, 91.2), (44.6, 91.2)]), ("F", [(41.7, 74.7), (45.6, 74.7), (45.6, 77.5), (47.6, 77.5), (47.6, 83.8), (44.4, 83.8), (44.4, 79.0), (41.7, 79.0)]), ("V", OUTF)]}   # Streifen von R606 zum Ausgang: beide Straenge des 10-Ohm-Shunts gleich niederohmig (F-12)
P = {f"P{c}_{k}": [(l, [(x + dx, y) for x, y in p]) for l, p in v] for c, dx in (("A", 0), ("B", 47)) for k, v in A.items()}
P["LD_IN"] = [("FB", [(96.2, 118.2), (102.2, 118.2), (102.2, 120.2), (104.4, 120.2), (104.4, 127.0), (96.2, 127.0)])]
P["LD_F"] = [("FB", [(97.0, 100.2), (109.2, 100.2), (109.2, 119.4), (102.8, 119.4), (102.8, 116.6), (97.0, 116.6)])]
P["LD_OUT"] = [("FB", rect(113.6, 98.2, 123.4, 131.0))]
P["+24V_IN"] = [("F", rect(168.4, 133.0, 178.0, 136.4))]
P["V24_FU"] = [("F", rect(168.4, 125.0, 172.0, 131.2))]
P["V24_D"] = [("F", [(172.4, 118.6), (179.2, 118.6), (179.2, 122.2), (178.6, 123.4), (181.8, 125.0), (181.8, 127.8), (178.6, 127.8), (178.2, 126.0), (175.8, 126.0), (175.8, 128.0), (172.4, 128.0)])]
P["+24V_F"] = [("F", [(160.2, 111.0), (164.6, 111.0), (167.8, 109.0), (172.0, 109.0), (172.0, 112.8), (169.6, 113.6), (169.6, 121.8), (166.0, 121.8), (166.0, 114.2), (160.2, 114.2)])]
P["+5V"] = [("FB", [(131.4, 102.4), (143.0, 102.4), (143.0, 106.6), (138.2, 106.6), (138.2, 111.4), (132.6, 111.4), (132.6, 136.6), (128.8, 136.6), (128.8, 107.0), (131.4, 107.0)])]
# Inselkante auf L2 nach REVIEW-PLACE-01 F3
ISL = [(0.6, 70.5), (95.0, 70.5), (95.0, 87.0), (123.5, 87.0), (123.5, 139.4), (0.6, 139.4)]          # PGND-Insel
H3R = (5.0, 135.0, 5.0)                                                             # Ring um die GND-Bohrung H3 (5,1 mm sind bis D601 frei)
G24 = [(160.4, 106.0), (188.0, 106.0), (188.0, 139.4), (160.4, 139.4)]               # 24-V-Seite
GNDP = [(0.6, 0.6), (199.4, 0.6), (199.4, 139.4), (191.2, 139.4), (191.2, 103.0), (148.6, 103.0), (148.6, 128.8), (157.2, 128.8), (157.2, 139.4), (126.5, 139.4), (126.5, 84.0), (98.0, 84.0), (98.0, 67.5), (0.6, 67.5)]
VC = [(9.0, 6.0), (199.2, 6.0), (199.2, 56.6), (138.6, 56.6), (138.6, 139.2), (127.2, 139.2), (127.2, 56.6), (9.0, 56.6)]
P5 = [(139.2, 57.4), (199.2, 57.4), (199.2, 79.0), (148.0, 79.0), (148.0, 113.0), (139.2, 113.0)]   # R-09: rechts von x = 148 liegt GND unter LAN_SCK, LAN_MISO und LAN_CS_N
GND = [("GND", l, GNDP) for l in "F1B"] + [("PGND", l, ISL) for l in "F1B"] + [("GND24", l, G24) for l in "F1B"] + [("VCOIL", "3", VC), ("+5V", "3", P5)]
ISL3 = [(max(x, 4.9), y) for x, y in ISL]   # 3 mm Abstand zur GND-Leitung nach H3 am linken Rand
FILL3 = [("GND", GNDP), ("PGND", ISL3), ("GND24", G24)]   # Restflaeche auf L3: Kupferausgleich, Rueckleiter und Kuehlung, niedrigste Prioritaet
RESV = list(P)
# Kuehlflaechen am Drain der BSP149 (Auflage aus REVIEW-ARCH-01: mindestens 6 cm2 je Paar): Netz -> (Flaeche F.Cu, Flaeche B.Cu, Mitte der Drain-Fahne); Vias setzt stitch.py nach dem Routing
COOL = {"DIG1": (rect(39, 32.6, 55, 42.4), rect(36.6, 31, 62.4, 50.2), (48.3, 37.25)), "DIG1_L": (rect(41, 50.6, 55.4, 63.4), rect(36.6, 50.7, 64.6, 64.4), (50.85, 54.85)),
        "DIG2": (rect(76.4, 44.8, 96, 55), rect(72.6, 41, 101, 57.6), (87.15, 47.1)), "DIG2_L": (rect(78, 26, 96, 33.6), rect(73, 24, 101, 40.5), (87.15, 28.0)),
        "DIG3": (rect(142.4, 23.4, 160.4, 42.2), rect(139.6, 22.4, 163, 43), (150.55, 35.8)), "DIG3_L": (rect(142.4, 50.4, 160, 60), rect(139.6, 43.4, 163, 63.6), (150.7, 54.9)),
        "DIG4": (rect(179.6, 42, 197, 57), rect(175.2, 40, 197, 59.6), (184.35, 47.3)), "DIG4_L": (rect(161, 42.6, 173, 58.8), rect(163.4, 40, 174.8, 60), (166.75, 50.0))}
LANF = (179.4, 84.0, 199.7, 103.0)   # Koerper der RJ45-Buchse J1201
NOVIA = []   # Gassen ohne Via-Feld
def inside(x, y, p, m):
    c = False; d = 1e9; j = len(p) - 1
    for i in range(len(p)):
        (x1, y1), (x2, y2) = p[i], p[j]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        l = (x2 - x1) ** 2 + (y2 - y1) ** 2; t = max(0, min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / l)); d = min(d, math.hypot(x - x1 - t * (x2 - x1), y - y1 - t * (y2 - y1))); j = i
    return c and d >= m
def main(src, dst, what):
    import pcbnew, spec, board
    B = pcbnew.LoadBoard(src); FMM, TMM = pcbnew.FromMM, pcbnew.ToMM; OX, OY = board.OX, board.OY; V = lambda x, y: pcbnew.VECTOR2I(FMM(x + OX), FMM(y + OY))
    LY = {"F": pcbnew.F_Cu, "1": pcbnew.In1_Cu, "3": pcbnew.In2_Cu, "B": pcbnew.B_Cu}; pads = {(f.GetReference(), p.GetNumber()): p for f in B.GetFootprints() for p in f.Pads()}; net = {n: pads[ps[0]].GetNet() for n, ps in spec.NETS.items()}
    nur = what.split(":")[1].split(",") if ":" in what else None; what = what.split(":")[0]   # vias:LD_F,LD_IN setzt nur diese Felder
    if what in ("vias", "alles"):
        obs = [(p, p.GetEffectivePolygon(p.GetPrincipalLayer() if hasattr(p, "GetPrincipalLayer") else pcbnew.F_Cu, pcbnew.ERROR_OUTSIDE), TMM(p.GetPosition().x) - OX, TMM(p.GetPosition().y) - OY, TMM(p.GetBoundingRadius()), TMM(p.GetDrillSize().x) / 2) for f in B.GetFootprints() for p in f.Pads() if TMM(p.GetPosition().y) - OY < 142]
        cnt = {}; done = []
        for n, L in P.items():
            if nur and n not in nur: continue
            for l, poly in L:
                if l not in ("FB", "V"): continue
                xs = [a for a, _ in poly]; ys = [b for _, b in poly]; y = min(ys) + .8; st, gap = (.2, 1.15) if l == "V" else (.4, 1.6); mine = []
                while y < max(ys):
                    x = min(xs) + .8
                    while x < max(xs):
                        if inside(x, y, poly, .55 if l == "V" else .7) and all(math.hypot(x - a, y - b) >= gap - 1e-6 for a, b in mine) and not any(a < x < c and b < y < d for a, b, c, d in NOVIA):
                            ok = True
                            for p, s, px, py, r, h in obs:
                                q = math.hypot(px - x, py - y)
                                if q > r + 1.2: continue
                                # Vias nicht in SMD-Pads (Loetzinnabfluss) und mit Abstand zu Bohrungen und fremden Pads
                                if s.Collide(V(x, y), FMM(.4 + (.12 if p.GetNetname() == net[n].GetNetname() else .27))) or (h and q < h + .2 + .3): ok = False; break
                            if ok:
                                v = pcbnew.PCB_VIA(B); v.SetPosition(V(x, y)); v.SetWidth(FMM(.8)); v.SetDrill(FMM(.4)); v.SetNet(net[n]); B.Add(v); cnt[n] = cnt.get(n, 0) + 1; mine.append((x, y))
                        x += st
                    y += st
        print("Vias:", cnt)
    if what.startswith("fuellen:"):   # vorhandene Flaechen nur neu fuellen, z. B. fuellen:GND_F. Alle anderen behalten ihr geprueftes Kupfer
        w = set(what[8:].split(",")); L = [z for z in B.Zones() if z.GetZoneName() in w]; assert {z.GetZoneName() for z in L} == w, "Flaeche fehlt"; q = pcbnew.ZONES(); [q.append(z) for z in L]; pcbnew.ZONE_FILLER(B).Fill(q)
    if what in ("zonen", "alles"):
        assert not list(B.Zones()), "Die Platine hat schon Flaechen: fuellen:<Namen> verwenden, sonst liegt jede doppelt"
        def zone(n, l, poly, prio, name, clr, solid):
            z = pcbnew.ZONE(B); z.SetLayer(LY[l]); o = z.Outline(); o.NewOutline()
            for x, y in poly: o.Append(V(x, y))
            z.SetNet(net[n]); z.SetAssignedPriority(prio); z.SetZoneName(name); z.SetLocalClearance(FMM(clr)); z.SetMinThickness(FMM(.25)); z.SetThermalReliefGap(FMM(.25)); z.SetThermalReliefSpokeWidth(FMM(.4))
            z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if solid else pcbnew.ZONE_CONNECTION_THERMAL); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); B.Add(z)
        for n, L in P.items():
            for i, (ls, poly) in enumerate(L):
                for l in ls.replace("V", ""): zone(n, l, poly, 20, f"{n}_{l}{i}", .25, True)
        for n, (pf, pb, _) in COOL.items():
            for l, poly in (("F", pf), ("B", pb)): zone(n, l, poly, 5, f"KUEHL_{n}_{l}", .2, True)
        for prio, n in ((4, "DMM_HI_P"), (3, "DMM_LO_P")):   # Sammelleitungen zum Multimeter: Kupfer neben den 1-mm-Bahnen, damit der Weg unter 0,5 Ohm bleibt (Abnahme im Konzept)
            for l in "FB":
                s = pcbnew.SHAPE_POLY_SET()
                for q in B.GetTracks():
                    if q.GetClass() == "PCB_TRACK" and q.GetLayer() == LY[l] and q.GetNetname() == net[n].GetNetname() and TMM(q.GetWidth()) > .9: q.TransformShapeToPolygon(s, LY[l], FMM(1.0), FMM(.02), pcbnew.ERROR_INSIDE)
                s.Simplify()
                for i in range(s.OutlineCount()): c = s.Outline(i); zone(n, l, [(TMM(c.CPoint(j).x) - OX, TMM(c.CPoint(j).y) - OY) for j in range(c.PointCount())], prio, f"KUEHL_{n}_{l}{i}", .2, True)
        for n, l, poly in GND: zone(n, l, poly, 1, f"{n}_{l}", .2 if l != "1" else .25, False)
        for n, poly in FILL3: zone(n, "3", poly, 0, f"{n}_3", .25, False)
        for z in B.Zones():
            if z.GetZoneName().startswith("PGND"): z.SetThermalReliefSpokeWidth(FMM(1.0))   # Laststrom ueber die Stege
        k = pcbnew.ZONE(B); k.SetIsRuleArea(True); s = pcbnew.LSET(); [s.AddLayer(LY[l]) for l in "F13B"]; k.SetLayerSet(s); k.SetZoneName("H3-Ring"); o = k.Outline(); o.NewOutline()   # Masseinsel haelt Abstand zur GND-Bohrung H3
        for i in range(48): o.Append(V(H3R[0] + H3R[2] * math.cos(i * math.pi / 24), H3R[1] + H3R[2] * math.sin(i * math.pi / 24)))
        k.SetDoNotAllowZoneFills(True) if hasattr(k, "SetDoNotAllowZoneFills") else k.SetDoNotAllowCopperPour(True); k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(False); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False); B.Add(k)
        k = pcbnew.ZONE(B); k.SetIsRuleArea(True); s = pcbnew.LSET(); [s.AddLayer(LY[l]) for l in "FB"]; k.SetLayerSet(s); k.SetZoneName("PGND-Verbindung"); o = k.Outline(); o.NewOutline()   # Bezug fuer die DRC-Ausnahme an JP801 und R802, verbietet selbst nichts
        for x, y in rect(98.0, 83.0, 105.0, 88.0): o.Append(V(x, y))
        k.SetDoNotAllowZoneFills(False) if hasattr(k, "SetDoNotAllowZoneFills") else k.SetDoNotAllowCopperPour(False); k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(False); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False); B.Add(k)
        k = pcbnew.ZONE(B); k.SetIsRuleArea(True); s = pcbnew.LSET(); [s.AddLayer(LY[l]) for l in "FB"]; k.SetLayerSet(s); k.SetZoneName("LAN-Buchse frei"); o = k.Outline(); o.NewOutline()   # kein Fuellkupfer und keine Vias unter der Buchse J1201 (F-04)
        for x, y in rect(*LANF): o.Append(V(x, y))
        k.SetDoNotAllowZoneFills(True) if hasattr(k, "SetDoNotAllowZoneFills") else k.SetDoNotAllowCopperPour(True); k.SetDoNotAllowTracks(False); k.SetDoNotAllowVias(True); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False); B.Add(k)
        pcbnew.ZONE_FILLER(B).Fill(B.Zones())
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("geschrieben", dst, len(list(B.Zones())), "Zonen")
if __name__ == "__main__": main(*sys.argv[1:4])
