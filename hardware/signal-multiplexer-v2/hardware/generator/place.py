"""Platzierung mux-v2: Funktionsgruppen, feste Anker, Regeln je Gruppe. Loest jede Gruppe fuer sich (sa.exe), schreibt poses.json und Vorschau.
Aufruf: python -X utf8 place.py <geo.json> <ausgabeordner> [sekunden] [gruppe,gruppe]"""
import json, sys, os, re, subprocess, concurrent.futures as cf
import spec
HERE = os.path.dirname(os.path.abspath(__file__)); SA = os.path.join(HERE, "..", ".tools", "bin", "sa.exe")
W, H = 200.0, 140.0
def rr(s):  # "R101-104 C5" -> Liste
    o = []
    for x in s.split():
        m = re.match(r"([A-Z]+)(\d+)-(\d+)$", x)
        o += [f"{m[1]}{i}" for i in range(int(m[2]), int(m[3]) + 1)] if m else [x]
    return o
FIX = {"H1": (5, 5, 0), "H2": (195, 5, 0), "H3": (5, 135, 0), "H4": (195, 135, 0)}
GROUPS = {}   # name: dict(refs, region, pairs, ext, weights, margin)
def G(name, refs, region, pairs="", ext=None, wt=None, m=None, title="", sub=None):
    r = rr(refs); GROUPS[name] = dict(refs=r, region=region, pairs=[p for p in (q.split() for q in pairs.split(",")) if p], ext=ext or {}, wt=wt or {}, m=m or {}, title=title, sub=sub or {})
YB = 57.5  # Grenze obere Haelfte / Busstreifen
# ---- LAN
FIX["J1201"] = (183.2, 98.0, 90)
FIX.update({"U1201": (167.45, 94.05, 180), "R1206": (176.85, 89.7, 0), "C1214": (176.85, 91.3, 0), "C1213": (176.85, 92.9, 0), "R1205": (176.85, 94.5, 0), "C1212": (176.85, 88.1, 180), "R1203": (174.2, 98.75, 90), "R1204": (177.2, 98.75, 90), "C1206": (173.65, 92.35, 90), "R1202": (173.65, 89.2, 90), "Y1201": (160.1, 92.9, 270), "C1201": (157.5, 92.0, 270), "C1202": (157.5, 95.7, 270), "R1201": (155.9, 93.2, 270)})
KEEP = {"_tx": (172.75, 95.35, 178.6, 97.15), "_rx": (172.75, 93.95, 175.3, 95.3), "_spi": (158.4, 95.2, 162.15, 97.4)}  # Freiraeume fuer Leitungen
G("01-lan", "U1201 J1201 Y1201 C1201-1217 R1201-1210 FB1201 D1201-1204", (157.5, 81.5, 200, 101.5),
  "C1205.1 U1201.4 6 1,C1207.1 U1201.11 6 1,C1208.1 U1201.17 6 1,C1209.1 U1201.21 6 1,C1210.1 U1201.15 2 3,C1216.1 U1201.28 6 1,C1217.1 FB1201.1 2 1,C1203.1 U1201.20 8 1,C1204.1 U1201.22 8 1,FB1201.2 U1201.4 1 4,"
  "R1203.1 C1205.1 1 2,R1204.1 C1205.1 1 2,R1207.1 C1205.1 1 2,C1215.2 J1201.8 2 3,R1210.2 U1201.36 1 3",
  ext={"LAN_CS_N": (None, 79, .5), "LAN_SCK": (None, 79, .5), "LAN_MISO": (None, 79, .5), "LAN_MOSI": (None, 79, .5), "LAN_RST_N": (None, 79, .5), "LAN_INT_N": (None, 79, .5)},
  wt={"LAN_TX_[NP]": 6, "LAN_RX_[NP]": 6, "LAN_RXC_[NP]": 6, "LAN_X[IO]": 6}, title="Ethernet W5500 mit Magjack")
# ---- 24-V-Eingang und Wandler
FIX.update({"U901": (151.5, 115.0, 180), "J901": (176, 134.8, 0), "J902": (131, 134.8, 0)})
G("02-versorgung", "J901 J902 F901 F902 D901-905 C901-911 L901 U901 R901-903", (126.5, 101.5, 199, 140),
  "C903.1 U901.1 5 1,C904.1 U901.1 3 1,C901.1 D902.1 3 1,C902.1 L901.1 3 1,C905.1 U901.2 1 3,C906.1 U901.6 4 2,C907.1 U901.6 4 2,C908.1 U901.6 2 2,D903.1 U901.6 3 3,D904.1 J902.2 3 2,C909.1 J902.2 3 2,C910.1 J902.2 2 2,R902.1 J902.2 1 2,F902.1 U901.6 1 5,D905.2 R901.2 1 1,C903.2 U901.2 3 2,C902.2 D902.2 2 2,C905.2 U901.4 .5 5",
  ext={"VCOIL_OK": (None, 99, .3)}, wt={"\\+24V_IN": 4, "V24_FU": 4, "V24_D": 3, "\\+24V_F": 4}, title="24-V-Eingang, isolierter 5-V-Wandler, Not-Halt", sub={k: (126, 98, 138, 131) for k in "C906 C907 C908 D903 F902".split()})
# ---- Pruefspitzen
PITCH = 13.5  # Abstand der SMA-Buchsen, damit ein Drehmomentschluessel greift (REVIEW-PLACE-01 W2)
TP = {1: ("K501", 44, 80.5), 2: ("", 80.5, 117), 3: ("K503", 117, 155), 4: ("K502", 155, 199)}
for n, (xk, x0, x1) in TP.items():
    a = x0 + 4.7; s1, s2 = a + PITCH, a   # Kante einheitlich: Oszilloskop, Prüfspitze, HEAD (REVIEW-PLACE-01 B1)
    FIX[f"K{n}01"] = (s1 + 1.6, 13.75, 270)
    FIX[f"J{n}01"] = (s1, 4.2, 0); FIX[f"J{n}02"] = (s2, 4.2, 0); FIX[f"J{n}03"] = (a + PITCH + 7.6, 4.2, 0)
    k6 = f" K{n}06" if n > 2 else ""
    ext = {x: (None, YB, .4) for x in (f"DIG{n}_SEL", "VTEST", f"HEAD{n}_ADC", f"DIG{n}_ADC", "DMM_HI_P", "DMM_LO_P", "GEN_BUS", "SENSE_HI", "SENSE_LO", "ISENSE_A", "ISENSE_B", "SRCK5", "RCK5", "G_N")}
    ext["SER5" if n == 1 else f"SER_{n-1}"] = (x0, YB, .4); ext[f"SER_{n}"] = (x1, YB, .4)
    if n == 1: ext["PRE_IN"] = (x0, 30, 3); ext["PRE_OUT"] = (x0, 30, 2)
    G(f"{n+2:02d}-pruefspitze-{n}", f"J{n}01-{n}03 K{n}01-{n}05{k6} {xk} Q{n}01-{n}02 D{n}01-{n}02 U{n}01 R{n}01-{n}08 C{n}01-{n}03 U110{n} C110{n}", (x0 + .3, 0, x1 - .3, YB - 1),
      f"C{n}01.1 U{n}01.5 5 1,C{n}02.1 R{n}07.2 2 1,C{n}03.1 R{n}08.2 1 1,C110{n}.1 U110{n}.2 4 2",
      ext=ext, wt={f"PROBE{n}": 8, f"P{n}_[ABC]": 5, f"P{n}_[DE]": 4 if n == 4 else 2, f"SC{n}.*": 5, f"DIG{n}(_S.|_G.|_L)?$": 3, "DRV_.*": .5, "HEAD._(SW|RSV)": .5, "VCOIL": .15}, m={"K": .55, "U11": .5, "Q": .3}, title=f"Prüfspitze {n}: Umschalter, Digitalschutz, Treiber")
# ---- Vorverstaerker, Generator, DMM
FIX.update({"J503": (16.5, 4.2, 0), "J501": (5.2, 12.8, 270), "J502": (5.2, 34.6, 270)})
G("07-vorverstaerker", "U501 D506 C501-510 R501-510 FB501", (21, 9, 44, 32),
  "C509.1 U501.8 3 1.5,C510.1 U501.8 6 1,C508.1 R502.2 3 2,C507.1 R510.1 1 2,FB501.2 C509.1 2 1.5,R509.1 C509.1 1 3,C503.2 R504.2 1 3",
  ext={"PRE_IN": (44, None, 5), "PRE_OUT": (44, None, 3)}, wt={"PRE_IN": 5, "PRE_[1AFG].*": 4, "PRE_O.*": 2, "PRE_VM": 1}, title="Vorverstärker 40 dB")
G("08-messgeraete", "J501 J502 J503 K504-506 F501 F502 D501-505", (0, 0, 44, YB - 1),
  "F502.2 J502.1 1 3", ext={"DMM_HI_P": (44, 55, .5), "DMM_LO_P": (44, 55, .5), "GEN_BUS": (44, 50, .5), "IQA_HI": (None, YB, .3), "IQA_LO": (None, YB, .3), "IQB_HI": (None, YB, .3), "IQB_LO": (None, YB, .3), "DRV_K50[456]": (44, 57, .1)},
  wt={"GEN_.*": 3, "DMM_.*": 2, "SENSE.*": 1, "IQ_.*": 1.5, "LOGND": 1, "VCOIL": .15}, m={"K": .55}, title="DMM-Umschaltung, Generatoreingang, Bezug")
# ---- Leistungspfade
def pw(h, A, dx):
    f = lambda s: re.sub(r"(?<=[A-Z])0", f"{h}0", re.sub(r"(?<=[A-Z])1(?=\d)", f"{h}1", s))
    F = {"J01": (14.4, 127, 180), "J02": (28, 134.8, 0), "J03": (39.6, 135.5, 0), "K01": (12, 103, 180), "C01": (8.6, 113, 0), "F01": (20.3, 117.2, 90), "D01": (5.2, 124.85, 270), "Q01": (13, 75.5, 180), "R03": (28.2, 73, 0), "K02": (36.6, 79.5, 0)}
    for k, (x, y, r) in F.items(): FIX[f(k)] = (x + dx, y, r)
    top = {f"ISENSE_{A}": (None, 58, .3), f"IS{A}_RAW": (None, 58, .3), f"IQ{A}_HI": (None, 58, .3), f"IQ{A}_LO": (None, 58, .3), f"DRV_SW{A}": (100, 58, .2), f"BYP_EN_{A}": (100, 58, .2), f"DRV_{f('K01')}": (100, 58, .2)}
    G(f"{9 + h - 6:02d}-leistung-{A.lower()}", f(("J01-603" if 0 else "J01 J02 J03") + " F01 K01 K02 Q01 Q02 Q03 U01 U02 U03 JP01 JP02 C01 C02 C03 C04 C05 " + " ".join(f"D{i:02d}" for i in range(1, 14)) + " " + " ".join(f"R{i:02d}" for i in range(1, 20))), (2 + dx, 57.5, 48.5 + dx, 140),
      f("C02.1 D01.1 1 4,C03.1 U01.5 5 1,C04.1 U02.2 4 1,C05.1 U02.4 4 1,D05.1 U02.4 1 3,R11.1 U02.4 1 3,D06.1 Q01.1 3 2,D06.2 Q01.3 3 2,Q03.3 Q01.3 3 2,D11.2 Q01.1 3 2,R13.2 Q01.3 1 3,U02.3 Q01.3 1 3,D02.1 R03.1 2 4,D02.2 J03.1 .5 10,R01.1 C01.1 1 3,R02.2 C01.2 1 3,U01.2 R03.1 6 2,U01.3 R03.2 6 2,R09.1 R05.1 4 2,R10.1 R06.2 4 2,D12.2 K02.2 1 3,Q02.3 K02.5 2 3,D09.1 K01.5 1 3,R19.1 Q02.1 1 1,R05.1 K02.1 2 6,R07.1 K02.1 2 6,R06.2 K02.4 3 3,R08.2 K02.4 3 3,D03.1 K02.4 2 3,D04.2 K02.4 2 3,D03.2 R03.2 1 9,D04.1 R03.2 1 9"),
      ext=top, wt={f"P{A}_(G|GE|D|12V|J.)$": 2.5, f"P{A}_(BK|BKZ|L.|LED)$": 1, f"P{A}_R.": 3, f"P{A}_(IN|F|SW|S|M|OUT)$": .3, "DRV_.*": .3}, m={"K": .4, "C": .1}, title=f"Leistungspfad {A}",
      sub={**{f(k): (2 + dx, 58, 48.3 + dx, 90) for k in "U02 U03 Q03 D05 D06 D11 C05 R11 R12 R13 R14 R15 R16 JP01 JP02".split()}, f("C04"): (2 + dx, 58, 48.3 + dx, 67.4), **{f(k): (29 + dx, 58, 48.3 + dx, 67.4) for k in "U01 C03 R04 R19".split()}, **{f(k): (21 + dx, 101, 48.3 + dx, 131) for k in "D03 D04 D02".split()}})
pw(6, "A", 0); pw(7, "B", 47)
FIX.update({"J801": (108.6, 123.75, 180), "J802": (118.0, 134.6, 90)})   # XT60, Umbau 24.12.2026: umbau_last_lan.py
G("11-last", "J801 J802 F801 D801 D802 D803 K801 R801 R802 JP801", (96, 74, 124.5, 140), "", ext={"DRV_K801": (117, 74, .3)}, wt={"LD_.*": 3, "DRV_K801": .3}, m={"K": .5}, title="Lastpfad und Massebrücke")
FIX.update({"K801": (112.1, 85.5, 270), "D801": (108.55, 117.4, 0), "F801": (100.6, 117.4, 90), "R802": (98.9, 85.5, 90), "JP801": (101.05, 85.5, 90)})
# ---- Steuerung
FIX.update({"J1001": (197.6, 61, 270), "J1002": (149.34, 78.78, 90)})
under = (147.6, 62.9, 171, 76.9); underR = (166, 62.9, 199.5, 76.9)
FIX["SW1001"] = (152.6, 85.6, 0)
G("12-steuerung", "J1001 J1002 D1001 C1001 C1002 SW1001 D1002 R1001", (148, 62.9, 199.5, 95), "C1002.1 J1002.16 3 2,C1001.1 J1002.19 3 2,D1001.1 J1002.19 2 3", wt={"RUN": 1, "LED_ST": 1, "LED_STA": 2}, sub={"C1001": underR, "C1002": underR, "D1001": underR, "D1002": (148.5, 88.8, 157, 95), "R1001": (148.5, 88.8, 157, 95)}, title="Raspberry Pi Pico 2")
G("13-adc-vtest", "U1003 C1004 R1020 U502 U503 R511-515 C511-515", under, "C1004.1 U1003.16 5 1,R1020.2 U1003.10 1 2,C514.1 R515.2 1 1,C515.1 R511.1 2 2,C513.1 U502.8 5 1,C512.1 U503.5 5 1,C511.1 U502.3 2 2,R513.1 U503.5 1 2,R514.1 U503.6 1 2,R515.2 U1003.15 1 6",
  ext={"ADC_.*": (None, 61, .5), "DIG._ADC": (None, 61, .3), "HEAD._ADC": (None, 61, .3), "VTEST": (150, 61, .3), "VTEST_SEL": (149.3, 61, .4)}, wt={"VT_.*": 2}, title="ADC und Prüfspannung VTEST")
G("14-treiberbus", "U1002 R1002-1009 C1003 U1006 Q1001 Q1002 C1012 R1010 R1011", underR, "C1003.1 U1002.14 5 1,C1012.1 U1006.14 5 1,R1009.2 Q1001.3 1 2",
  ext={"SER": (190, 61, .5), "SRCK": (187, 61, .5), "RCK": (185, 61, .5), "OUT_EN": (182, 61, .5), "SER5": (None, 61, .2), "SRCK5": (None, 61, .2), "RCK5": (None, 61, .2), "G_N": (None, 61, .2), "SER_RB": (177, 61, .4), "SER_OUT": (149, 61, .3), "VCOIL_OK": (169, 78, .3)}, title="Pegelwandler und Ausgangsfreigabe")
G("15-ueberstrom", "U1004 U1005 R1012-1017 R1019 R1021 R1022 C1005-1011", (126, 59, 147.5, 95), "C1005.1 U1004.8 5 1,C1006.1 U1005.14 5 1,C1007.1 U1004.3 2 2,C1008.1 U1004.2 2 2,C1009.1 U1004.6 2 2,C1010.1 U1005.1 2 2,C1011.1 U1005.13 2 2",
  ext={"IS._RAW": (126, None, .3), "BYP_EN_.": (147, 80, .3), "BYP_RST": (149, 80, .3)}, title="Überstromspeicher für K_BYP")
G("16-treiber-leistung", "U1105 U1106 C1105 C1106 C1107", (96, 57.5, 124.5, 74), "C1105.1 U1105.2 4 2,C1106.1 U1106.2 4 2,C1107.1 U1105.2 1 4",
  ext={"SER_4": (None, 57, .3), "SER_OUT": (125, None, .3), "DRV_K[67].*": (96, None, .3), "DRV_SW.": (96, None, .3), "SRCK5": (None, 57, .3), "RCK5": (None, 57, .3), "G_N": (None, 57, .3)}, m={"U11": .4}, title="Treiber für Leistungsrelais")
BIG = {"GND", "PGND", "GND24", "+5V", "+3V3", "VCOIL", "+3V3A", "+3V3_LAN", "+5V_HEAD", "SHIELD_LAN", "+5VA"}
NET = {(r, p): n for n, ps in spec.NETS.items() for r, p in ps}
ROT = {0: 0, 90: 1, 180: 2, 270: 3}

def solve(name, geo, out, secs, seed, start=None, obst=()):
    g = GROUPS[name]; refs = g["refs"]; nets = {}; L = []; idx = {r: i for i, r in enumerate(refs)}
    cnt = {}
    for r in refs:
        for p in {(a[0], a[3]) for a in geo[r]["pads"]}:
            n = NET.get((r, p[0]))
            if n: cnt[n] = cnt.get(n, 0) + 1
    def wn(n):
        for k, v in g["wt"].items():
            if re.fullmatch(k, n): return v
        return 0 if n in BIG else 1
    def ex(n):
        for k, v in g["ext"].items():
            if re.fullmatch(k, n): return v
    for n in cnt:
        if (cnt[n] > 1 and wn(n) > 0) or ex(n): nets[n] = len(nets)
    x0, y0, x1, y1 = g["region"]; parts = []
    order = list(refs) + [o for o in obst]
    for i, r in enumerate(order):
        G_ = geo[r]; fx = r in FIX or i >= len(refs)
        if fx: x, y, a = obst[r] if i >= len(refs) else FIX[r]
        elif start and r in start: x, y, a = start[r]
        else: x, y, a = (x0 + x1) / 2, (y0 + y1) / 2, 0
        m = .12
        for k, v in g["m"].items():
            if r + "$" == k or r.startswith(k): m = v
        if fx: m = 0.1
        b = G_["box"]; bx = [b]
        if r.startswith("SW") or r.startswith("H"): pass
        pads = {}
        for q in G_["pads"]:
            if q[0] and q[0] not in pads: pads[q[0]] = q
        g_ = [(q[1], q[2], nets.get(NET.get((r, q[0])), -1)) for q in G_["pads"] if q[0]]
        G_["pi"] = {}
        for k, q in enumerate([q for q in G_["pads"] if q[0]]): G_["pi"].setdefault(q[0], k)
        reg = (-50, -50, 300, 300) if fx else g["sub"].get(r, (x0, y0, x1, y1))
        L.append(f"{r} {int(fx)} {x} {y} {ROT[int(a) % 360]} {m} {len(bx)} {len(g_)} 4 " + " ".join(map(str, reg)))
        L += [" ".join(map(str, q)) for q in bx] + [" ".join(map(str, q)) for q in g_] + ["0 1 2 3"]
    for n in nets:
        e = ex(n) or (None, None, 0); L.append(f"{wn(n)} {int(e[0] is not None)} {e[0] or 0} {int(e[1] is not None)} {e[1] or 0} {e[2]}")
    ps = []
    for a, b, w, d in g["pairs"]:
        ra, pa = a.split("."); rb, pb = b.split("."); ps.append(f"{idx[ra]} {geo[ra]['pi'][pa]} {idx[rb]} {geo[rb]['pi'][pb]} {w} {d}")
    f = f"{out}/{name}-{seed}"; open(f + ".in", "w").write(f"{len(order)} {len(nets)} {len(ps)}\n" + "\n".join(L + ps) + "\n")
    p = subprocess.run([SA, f + ".in", f + ".out", str(secs), str(seed), str(g.get("T", 30)), str(g.get("span", 14))], capture_output=True, text=True)
    if p.returncode: raise SystemExit(f"{name}: sa {p.returncode} {p.stderr}")
    l = open(f + ".out").read().split("\n"); w, o, it = l[0].split()
    return name, float(w), float(o), {q.split()[0]: (float(q.split()[1]), float(q.split()[2]), int(q.split()[3])) for q in l[1:] if q and q.split()[0] in idx}, it

def draw(geo, poses, path, z=8, clip=(-3, -9, 203, 149), nets=()):
    """Vorschau als PNG: Courtyards farbig je Gruppe, Pad 1 rot. nets: Regex-Liste, deren Netze als Stern gezeichnet werden."""
    import colorsys
    from PIL import Image, ImageDraw, ImageFont
    X0, Y0, X1, Y1 = clip; im = Image.new("RGB", (int((X1 - X0) * z), int((Y1 - Y0) * z)), "white"); d = ImageDraw.Draw(im); P = lambda x, y: ((x - X0) * z, (y - Y0) * z)
    fnt = lambda s: ImageFont.truetype("arial.ttf", max(6, int(s * z)))
    d.rectangle([P(0, 0), P(W, H)], fill="#fafaf2", outline="black", width=2); gi = {r: i for i, g in enumerate(GROUPS.values()) for r in g["refs"]}
    for r, (x, y, a) in poses.items():
        b = geo[r]["box"]; c = [rotp(a, b[0], b[1]), rotp(a, b[2], b[3])]; X = sorted((c[0][0] + x, c[1][0] + x)); Y = sorted((c[0][1] + y, c[1][1] + y))
        col = tuple(int(v * 255) for v in colorsys.hls_to_rgb((gi.get(r, 0) * .27) % 1, .8, .6)); d.rectangle([P(X[0], Y[0]), P(X[1], Y[1])], fill=col, outline="#555")
        for p in geo[r]["pads"]:
            q = rotp(a, p[1], p[2]); cx, cy = P(q[0] + x, q[1] + y); s = .35 * z; d.ellipse([cx - s, cy - s, cx + s, cy + s], fill="#c00" if p[0] == "1" else "#444")
        s = min(2.4, max(.9, (X[1] - X[0]) / max(3, len(r)) * 1.4)); d.text(P((X[0] + X[1]) / 2, (Y[0] + Y[1]) / 2), r, fill="black", font=fnt(s), anchor="mm")
    for k, n in enumerate(n for n in spec.NETS if any(re.fullmatch(e, n) for e in nets)):
        q = [rotp(poses[r][2], a[1], a[2]) + poses[r][:2] if 0 else (rotp(poses[r][2], a[1], a[2])[0] + poses[r][0], rotp(poses[r][2], a[1], a[2])[1] + poses[r][1]) for r, p in spec.NETS[n] if r in poses for a in [next(a for a in geo[r]["pads"] if a[0] == p)]]
        col = tuple(int(v * 255) for v in colorsys.hls_to_rgb((k * .381) % 1, .4, .9)); left = q[1:]; tree = q[:1]
        while left:
            u, v = min(((u, v) for u in tree for v in left), key=lambda w: abs(w[0][0] - w[1][0]) + abs(w[0][1] - w[1][1])); d.line([P(*u), P(*v)], fill=col, width=2); tree.append(v); left.remove(v)
    im.save(path)
def rotp(a, x, y): return {0: (x, y), 90: (y, -x), 180: (-x, -y), 270: (-y, x)}[int(a) % 360]

def rect(geo, r, p, m=0.0):
    b = geo[r]["box"]; a = rotp(p[2], b[0], b[1]); c = rotp(p[2], b[2], b[3]); return min(a[0], c[0]) + p[0] - m, min(a[1], c[1]) + p[1] - m, max(a[0], c[0]) + p[0] + m, max(a[1], c[1]) + p[1] + m
def overlaps(geo, poses, m=0.0):
    L = [(r, rect(geo, r, p, m)) for r, p in poses.items()]; o = []
    for i, (a, A) in enumerate(L):
        for b, B in L[i + 1:]:
            w, h = min(A[2], B[2]) - max(A[0], B[0]), min(A[3], B[3]) - max(A[1], B[1])
            if w > 1e-6 and h > 1e-6: o.append((a, b, round(min(w, h), 2)))
    return o

if __name__ == "__main__":
    geo = json.load(open(sys.argv[1])); geo["SN"] = dict(fp="Seriennummer", box=[-4.6, -4.6, 4.6, 6.7], pads=[]); FIX["SN"] = (190.0, 116.0, 0)
    for k, (a, b, c, d) in KEEP.items(): geo[k] = dict(fp="frei", box=[-(c - a) / 2, -(d - b) / 2, (c - a) / 2, (d - b) / 2], pads=[]); FIX[k] = ((a + c) / 2, (b + d) / 2, 0)
    out = sys.argv[2]; secs = float(sys.argv[3]) if len(sys.argv) > 3 else 15; os.makedirs(out, exist_ok=True)
    sel = sys.argv[4].split(",") if len(sys.argv) > 4 else list(GROUPS)
    sel = [n for n in GROUPS if any(n.startswith(s) for s in sel)]
    allr = [r for g in GROUPS.values() for r in g["refs"]]; miss = [r for r in geo if r not in allr and r[0] != "H" and r != "SN" and r[0] != "_" and not r.startswith("TP")]
    dup = {r for r in allr if allr.count(r) > 1}; assert not miss and not dup, (miss, dup)
    pf = out + "/poses.json"; poses = json.load(open(pf)) if os.path.exists(pf) else {}
    best = {}
    # Hindernisse: feste Teile anderer Gruppen, die in die Region ragen
    def ob(n):
        g = GROUPS[n]; x0, y0, x1, y1 = g["region"]; o = {}
        for r in list(geo):
            p = FIX.get(r) or (poses.get(r) if not any(r in GROUPS[s]["refs"] for s in run) else None)
            if r in g["refs"] or not p: continue
            q = rect(geo, r, p)
            if q[2] > x0 - 3 and q[0] < x1 + 3 and q[3] > y0 - 3 and q[1] < y1 + 3: o[r] = tuple(p)
        return o
    sel = [n for n in sel if n != "10-leistung-b"] + (["09-leistung-a"] if "10-leistung-b" in sel and "09-leistung-a" not in sel else [])
    late = ["12-steuerung", "14-treiberbus", "02-versorgung", "08-messgeraete"]
    for run in ([n for n in sel if n not in late], [n for n in sel if n in late[:1] + late[2:]], [n for n in sel if n in late[1:2]]):
        if not run: continue
        with cf.ThreadPoolExecutor(14) as ex:
            for j in cf.as_completed([ex.submit(solve, n, geo, out, secs, s, None, ob(n)) for n in run for s in range(1, 1 + max(2, 14 // len(run)))]):
                n, w, o, p, it = j.result()
                if n not in best or w + 60 * o < best[n][0]: best[n] = (w + 60 * o, w, o, p)
        for n in run: print(f"{n:24s} Draht {best[n][1]:8.1f}  Überlapp {best[n][2]:.2f}", flush=True); poses.update(best[n][3])
        if "09-leistung-a" in run:   # Kanal B ist dieselbe Schaltung: identische Anordnung, 47 mm versetzt
            for r in GROUPS["09-leistung-a"]["refs"]:
                x, y, a = poses[r]; poses[re.sub(r"^([A-Z]+)6", r"\g<1>7", r)] = (round(x + 47, 3), y, a)
    poses.update({r: FIX[r] for r in ("H1", "H2", "H3", "H4", "SN")})
    print("Überlappungen:", overlaps(geo, poses))
    json.dump(poses, open(pf, "w")); draw(geo, poses, out + "/plan.png")
