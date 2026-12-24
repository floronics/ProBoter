"""Stufe 1: 50-Ohm-Netze, LAN-Paare, Quarz und Kelvin-Leitungen mit festen Koordinaten.
highspeed.py <board> <ziel>            setzt die Leitungen
highspeed.py freeze <router-ergebnis>  uebernimmt die geprueften 50-Ohm-Wege nach generator/rf.json"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); RF = os.path.join(HERE, "rf.json")
W = 0.21   # 100 Ohm differenziell mit 0,15 mm Spalt, siehe validation/2026-12-23-impedanz
def tracks():
    T = []  # (Netz, Lage, Breite, Punkte)
    a = lambda n, w, *p, l="F": T.append((n, l, w, list(p)))
    # LAN: Paar 0,21/0,15 mm. TX verlaesst den Chip schraeg nach oben, der Tausch gelingt an den versetzten Stiften der Buchse.
    a("LAN_TX_P", W, (171.61, 96.30), (172.50, 96.30), (173.37, 95.43), (178.95, 95.43), (181.40, 95.43), (181.93, 95.96), (181.93, 96.73), (183.20, 98.00))
    a("LAN_TX_N", W, (171.61, 96.80), (172.509, 96.80), (173.519, 95.79), (174.20, 95.79), (179.71, 95.79), (180.66, 96.74))
    a("LAN_TX_N", W, (174.20, 95.79), (174.20, 97.93))
    a("LAN_TX_P", W, (178.95, 95.43), (178.95, 94.95)); a("LAN_TX_P", W, (178.95, 94.95), (178.95, 95.30), (177.20, 97.05), l="B"); a("LAN_TX_P", W, (177.20, 97.05), (177.20, 97.93))
    a("LAN_RXC_P", W, (171.61, 94.30), (172.50, 94.30), (173.00, 93.80), (174.45, 93.80), (174.95, 93.30), (174.95, 91.46), (175.45, 90.96), (176.075, 90.96))
    a("LAN_RXC_P", W, (176.075, 90.96), (176.075, 89.36))
    a("LAN_RXC_N", W, (171.61, 94.80), (172.509, 94.80), (173.149, 94.16), (176.075, 94.16)); a("LAN_RXC_N", W, (176.075, 94.16), (176.075, 92.56))
    a("LAN_RX_P", W, (177.625, 90.96), (178.195, 90.39), (181.39, 90.39), (181.93, 90.93), (181.93, 94.19), (183.20, 95.46))
    a("LAN_RX_N", W, (177.625, 92.56), (179.76, 92.56), (180.66, 91.66))
    # Quarz: XO an den nahen Kontakt, XI zwischen den Kontaktreihen zum fernen
    a("LAN_XI", .2, (163.29, 93.80), (162.40, 93.80), (161.50, 92.90), (160.35, 92.90), (159.25, 91.80)); a("LAN_XI", .2, (159.25, 91.80), (158.67, 91.22), (157.50, 91.22)); a("LAN_XI", .2, (157.50, 91.22), (156.30, 92.42), (155.90, 92.42))
    a("LAN_XO", .2, (163.29, 94.30), (161.25, 94.30), (160.95, 94.00)); a("LAN_XO", .2, (160.95, 94.00), (160.95, 94.40), (160.35, 95.00), (157.58, 95.00), (157.50, 94.92)); a("LAN_XO", .2, (157.50, 94.92), (156.56, 93.98), (155.90, 93.98))
    # Kelvin-Paar vom 10-mOhm-Shunt zum INA240, Anschluss an der Innenseite der Pads
    for c, dx in (("A", 0), ("B", 47)):
        a(f"P{c}_S", .2, *[(x + dx, y) for x, y in ((30.67, 66.21), (30.67, 70.03), (28.60, 72.10), (28.60, 73.00), (25.24, 73.00))])
        a(f"P{c}_M", .2, *[(x + dx, y) for x, y in ((31.33, 66.21), (31.33, 70.05), (29.30, 72.08), (29.30, 73.00), (31.16, 73.00))])
    # Entladewiderstaende R602/R702: PGND-Via neben dem Pad, die Flaeche PA_F/PB_F laesst rechts keinen Platz
        a("PGND", .4, (19.30 + dx, 112.3625), (17.30 + dx, 112.3625))
    # GND-Bohrung H3 liegt in der PGND-Ecke: Anschluss an GND ueber In2 am linken Rand, ohne Laststrom
    a("GND", 1.0, (5.0, 135.0), (1.6, 131.6), (1.6, 65.8), l="3")
    # Versorgung von U1201 links: benachbarte Stifte, Vias versetzt unter dem Gehaeuse
    a("GND", .25, (163.29, 93.30), (164.60, 93.30)); a("+3V3", .25, (163.29, 92.80), (164.05, 92.80), (164.60, 92.25))
    # 1,2 V: gerade vom Stift 22 an C1204 vorbei, Via fuer den Testpunkt zwischen C1204 und C1203
    a("LAN_1V2", .25, (165.70, 89.885), (165.70, 87.875)); a("LAN_1V2", .25, (165.70, 87.875), (164.905, 87.875))
    V = [("LAN_1V2", 165.70, 87.875), ("GND", 1.6, 65.8), ("GND", 164.60, 93.30), ("+3V3", 164.60, 92.25), ("PGND", 17.30, 112.3625), ("PGND", 64.30, 112.3625), ("LAN_TX_P", 178.95, 94.95), ("LAN_TX_P", 177.20, 97.05)]
    if os.path.exists(RF):
        for n, L in json.load(open(RF)).items():
            for w, p in L: T.append((n, "F", w, [tuple(q) for q in p]))
    return T, V
def main(src, dst):
    import pcbnew, spec, board
    B = pcbnew.LoadBoard(src); FMM = pcbnew.FromMM; V2 = lambda x, y: pcbnew.VECTOR2I(FMM(x + board.OX), FMM(y + board.OY)); pads = {(f.GetReference(), p.GetNumber()): p for f in B.GetFootprints() for p in f.Pads()}; far = []
    T, V = tracks()
    def snap(n, q):
        for r, k in spec.NETS[n]:
            c = pads[(r, k)].GetPosition(); x, y = pcbnew.ToMM(c.x) - board.OX, pcbnew.ToMM(c.y) - board.OY
            if abs(x - q[0]) < .03 and abs(y - q[1]) < .03: return x, y
        return q
    for n, l, w, p in T:
        N = pads[spec.NETS[n][0]].GetNet()
        p = [snap(n, p[0]), *p[1:-1], snap(n, p[-1])]
        for a, b in zip(p, p[1:]):
            t = pcbnew.PCB_TRACK(B); t.SetLayer({"F": pcbnew.F_Cu, "3": pcbnew.In2_Cu, "B": pcbnew.B_Cu}[l]); t.SetWidth(FMM(w)); t.SetStart(V2(*a)); t.SetEnd(V2(*b)); t.SetNet(N); B.Add(t)
    for n, x, y in V: v = pcbnew.PCB_VIA(B); v.SetPosition(V2(x, y)); v.SetWidth(FMM(.6)); v.SetDrill(FMM(.3)); v.SetNet(pads[spec.NETS[n][0]].GetNet()); B.Add(v)
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("Stufe 1:", len(T), "Züge,", len(V), "Vias")
def freeze(res):
    o = {}; n = None
    for ln in open(res):
        w = ln.split()
        if w[0] == "N": assert w[2] == "0" and w[3] == "0", ln; n = w[1]
        elif w[0] == "S": o.setdefault(n, []).append((float(w[2]), [[float(w[3]), float(w[4])], [float(w[5]), float(w[6])]]))
        elif w[0] == "V": raise SystemExit("Via in einem 50-Ohm-Netz: " + n)
    json.dump(o, open(RF, "w"), indent=0); print("rf.json:", len(o), "Netze")
if __name__ == "__main__": freeze(sys.argv[2]) if sys.argv[1] == "freeze" else main(*sys.argv[1:3])
