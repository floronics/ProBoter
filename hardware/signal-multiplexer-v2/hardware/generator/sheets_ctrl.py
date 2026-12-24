from dh import *
from sheets_power import hang, led
def supply(d):
    s = d.sheet("supply.kicad_sch", "Versorgung", paper="auto", comment="24-V-Eingang, isolierter 5-V-Wandler, Not-Halt und Relaisversorgung"); q = D(s)
    s.block_start("24-V-EINGANG UND ISOLIERTER WANDLER 5 V / 4 A (S1, L6)"); X, Y = 50.8, 76.2; X = round(X / 1.27) * 1.27
    q.at("J901", 1, X, Y, rot=0, mirror="y"); a, b = q.pin("J901", 1), q.pin("J901", 2); yg = Y + 27.94; q.at("F901", 1, a[0] + 25.4, Y, {1: L, 2: R}); q.w(a, ("F901", 1)); q.w((a[0] + 10.16, Y), (a[0] + 10.16, Y - 5.08)); s.power("mux:+24V_IN", a[0] + 10.16, Y - 5.08)
    f = q.pin("F901", 2); q.at("D901", 2, f[0] + 12.7, Y, {2: L, 1: R}); q.w(f, ("D901", 2)); s.label("V24_FU", f[0] + 1.27, Y); k = q.pin("D901", 1); xs = [k[0] + 7.62 + i for i in (0, 17.78, 35.56)]; q.at("L901", 1, xs[2] + 12.7, Y, {1: L, 2: R}); q.w(k, ("L901", 1)); s.label("V24_D", xs[2] + 2.54, Y)
    l2 = q.pin("L901", 2); xt = [l2[0] + 10.16 + i for i in (0, 17.78, 35.56)]; q.at("U901", 1, xt[2] + 17.78, Y, rot=0); q.w(l2, ("U901", 1)); s.wire((xt[2], Y), (xt[2], Y - 5.08)); s.power("mux:+24V_F", xt[2], Y - 5.08)
    low = []
    for ref, x in (("D902", xs[0]), ("C901", xs[1]), ("C902", xs[2]), ("C903", xt[0]), ("C904", xt[1])): e = hang(q, ref, x, Y); q.w(e, (x, yg)); low.append(x)
    q.p("TP901", xt[2] - 7.62, Y - 5.08); q.w(("TP901", 1), (xt[2] - 7.62, Y)); xj = b[0] + 10.16; q.w(b, (xj, b[1]), (xj, yg)); v = q.pin("U901", 2); xv = v[0] - 5.08; q.w(v, (xv, v[1]), (xv, yg)); s.wire((xj, yg), *[(x, yg) for x in low], (xv, yg)); s.wire((xs[1], yg), (xs[1], yg + 5.08)); s.power("mux:GND24", xs[1], yg + 5.08)
    q.p("TP905", xt[0] + 7.62, yg - 5.08); q.w(("TP905", 1), (xt[0] + 7.62, yg)); q.t("U901", 3); q.t("U901", 5)
    o, z = q.pin("U901", 6), q.pin("U901", 4); xo = [o[0] + 12.7 + i for i in (0, 17.78, 33.02, 48.26, 66.04)]; q.w(o, (xo[4] + 15.24, Y)); s.wire((xo[4] + 15.24, Y), (xo[4] + 15.24, Y - 5.08)); s.power("+5V", xo[4] + 15.24, Y - 5.08); lo = []
    for ref, x in (("C906", xo[0]), ("C907", xo[1]), ("C908", xo[2]), ("D903", xo[3])): e = hang(q, ref, x, Y); q.w(e, (x, yg)); lo.append(x)
    e = hang(q, "R901", xo[4], Y); q.at("D905", 2, xo[4], e[1] + 5.08, {2: U, 1: DN}); q.w(e, ("D905", 2)); q.t("D905", 1)
    q.p("TP902", xo[3] + 7.62, Y - 5.08); q.w(("TP902", 1), (xo[3] + 7.62, Y)); xz = z[0] + 5.08; q.w(z, (xz, z[1]), (xz, yg)); s.wire((xz, yg), *[(x, yg) for x in lo]); s.wire((xo[1], yg), (xo[1], yg + 5.08)); s.power("GND", xo[1], yg + 5.08); q.p("TP904", xo[0] + 7.62, yg - 5.08); q.w(("TP904", 1), (xo[0] + 7.62, yg))
    yc = yg + 17.78; q.at("C905", 1, (xv + xz) / 2 // 1.27 * 1.27 - 3.81, yc, {1: L, 2: R}); q.t("C905", 1, 5.08); q.t("C905", 2, 5.08)
    s.note("D901 schützt vor Verpolung. SMBJ28A klemmt bei 45 V. Der Wandler arbeitet von 9 bis 36 V, sein Eingangsfilter besteht aus C901 bis C904 und L901.\nStrombedarf: 28 Signalrelais und 5 Leistungsrelais 0,99 A, gesamt 1,9 A bei 4 A Nennstrom.\nCTRL offen = Wandler ein, TRIM offen = 5,0 V. C905 (2,2 nF / 2 kV) führt Gleichtaktstrom zurück.\nABWEICHUNG A3: URB2405YMD-20WR3 statt Traco TEN 10.", X, yg + 27.94, 1.27); s.block_end()
    # ---- Not-Halt
    s.block_start("NOT-HALT UND RELAISVERSORGUNG VCOIL (S6)"); X, Y = 50.8, 177.8; q.at("J902", 1, X, Y, rot=0, mirror="y"); a, b = q.pin("J902", 1), q.pin("J902", 2); q.w(a, (a[0] + 5.08, Y), (a[0] + 5.08, Y - 5.08)); s.power("+5V", a[0] + 5.08, Y - 5.08); y = b[1]
    xs = [b[0] + 20.32 + i for i in (0, 17.78, 33.02, 48.26)]; q.w(b, (xs[3] + 15.24, y)); s.wire((xs[3] + 15.24, y), (xs[3] + 15.24, y - 5.08)); s.power("mux:VCOIL", xs[3] + 15.24, y - 5.08)
    for ref, x, p in (("D904", xs[0], 1), ("C909", xs[1], 1), ("C910", xs[2], 1)): e = hang(q, ref, x, y, pin=p, other=3 - p); q.t(ref, 3 - p)
    q.p("TP903", xs[3] + 7.62, y - 5.08); q.w(("TP903", 1), (xs[3] + 7.62, y)); m = hang(q, "R902", xs[3], y); ym = m[1] + 2.54; q.at("R903", 1, xs[3], ym + 5.08, {1: U, 2: DN}); q.w(m, ("R903", 1)); q.t("R903", 2); q.w((xs[3], ym), (xs[3] + 33.02, ym)); q.end("VCOIL_OK", xs[3] + 33.02, ym); hang(q, "C911", xs[3] + 17.78, ym); q.t("C911", 2)
    s.note("J902: Öffner des Not-Halts, zwischen +5V und VCOIL. Ohne Not-Halt eine Brücke einsetzen. Leitung und Kontakt zusammen höchstens 100 mOhm.\nOffen: Alle Relais fallen ab und beide Halbleiterschalter sperren. VCOIL_OK löscht den Freigabespeicher U1006.", X, Y + 38.1, 1.27); s.block_end()
    s.block_start("VERSORGUNG DER HEAD-STECKER (S10)"); X, Y = 254.0, 177.8; q.at("F902", 1, X, Y, {1: L, 2: R}); q.t("F902", 1); q.t("F902", 2); s.note("Selbstrückstellend, 0,5 A für alle vier Stecker.", X - 10.16, Y + 12.7, 1.27); s.block_end()
    s.block_start("VERSORGUNGSFLAGGEN FÜR DIE ERC"); X, Y = 50.8, 254.0
    for i, n in enumerate(("GND", "GND24", "+24V_IN", "+24V_F", "VCOIL", "+5V_HEAD")): q.flag(n, X + 20.32 * i, Y)
    s.block_end()
    s.block_start("BEFESTIGUNG: SCHRAUBENLÖCHER AN GND"); X, Y = 304.8, 254.0
    for i in range(4): q.p(f"H{i+1}", X + 15.24 * i, Y); q.t(f"H{i+1}", 1)
    s.block_end(); s.arrange(); return s
def control(d):
    s = d.sheet("control.kicad_sch", "Steuerung", paper="auto", comment="Raspberry Pi Pico 2 H, Pegelwandler, ADC und Schutzlogik"); q = D(s)
    s.block_start("RASPBERRY PI PICO 2 H, GESTECKT (S5, S9)"); X, Y = 101.6, 101.6
    q.p("J1001", X, Y); q.p("J1002", X + 71.12, Y)
    for k in range(1, 21): q.t("J1001", k, 5.08 if (("J1001", str(k)) in PINNET and q.net("J1001", k) == "GND") else 2.54)
    for k in range(1, 20):
        if k == 19: continue
        q.t("J1002", k, 5.08 if (("J1002", str(k)) in PINNET and q.net("J1002", k) == "GND") else 2.54)
    q.t("J1002", 20)
    X2 = X + 152.4; q.at("D1001", 2, X2, Y - 20.32, {2: L, 1: R}); q.t("D1001", 2); k = q.pin("D1001", 1); q.w(k, (k[0] + 33.02, k[1])); s.label("VSYS", k[0] + 2.54, k[1]); hang(q, "C1001", k[0] + 17.78, k[1]); q.t("C1001", 2); s.power("PWR_FLAG", k[0] + 33.02, k[1]); v = q.pin("J1002", 19); q.t("J1002", 19)
    q.p("C1002", X2 + 5.08, Y + 12.7); q.ts("C1002", "1 2"); q.p("TP1001", X2 + 25.4, Y + 7.62); q.t("TP1001", 1); q.p("TP1009", X2 + 40.64, Y + 7.62); q.t("TP1009", 1)
    for i, r in enumerate(("R1021", "R1022")): q.at(r, 1, X2 + 45.72, Y + 35.56 + 12.7 * i, {1: L, 2: R}); q.t(r, 1); q.t(r, 2)
    q.at("SW1001", 1, X2 + 5.08, Y + 35.56, {1: L, 2: R}); q.t("SW1001", 1); q.t("SW1001", 2); q.at("R1001", 1, X2 + 5.08, Y + 48.26, {1: L, 2: R}); q.t("R1001", 1); a = q.pin("R1001", 2); q.at("D1002", 2, a[0] + 7.62, a[1], {2: L, 1: R}); q.w(a, ("D1002", 2)); q.t("D1002", 1)
    s.note("Der Pico steckt auf zwei Buchsenleisten: J1001 = Pico-Pins 1 bis 20, J1002 = Pico-Pins 21 bis 40 (Pin 1 = Pico-Pin 21).\nD1001 verhindert Rückspeisung, wenn nur USB angeschlossen ist. 3V3_OUT versorgt Logik, ADC und LAN mit höchstens 300 mA.\nSWD liegt am Stecker des Pico 2 H. Die Firmware muss den Watchdog des RP2350 nutzen und nach dem Start zuerst 48 Nullen schieben.\nR1021 und R1022: GP26 und GP27 lesen den Überstromspeicher nur mit. Ein falsch als Ausgang gesetzter Pin kann ihn nicht überstimmen (M5).", X - 25.4, Y + 71.12, 1.27); s.block_end()
    # ---- Pegelwandler
    s.block_start("PEGELWANDLER 3,3 V AUF 5 V FÜR DIE RELAISTREIBER (S2)"); X, Y = 50.8, 254.0
    for i, (n, o, oe, sig, rp, rs, tp, unit) in enumerate((("2", "3", "1", "SER", "R1002", "R1006", "TP1003", 1), ("5", "6", "4", "SRCK", "R1003", "R1007", "TP1004", 2), ("9", "8", "10", "RCK", "R1004", "R1008", "TP1005", 3))):
        y = Y + 30.48 * i; q.at("U1002", n, X + 33.02, y, unit=unit, rot=0); s.wire((X, y), (X + 33.02, y)); q.end(sig, X, y, L); hang(q, rp, X + 15.24, y); q.t(rp, 2); q.t("U1002", oe, unit=unit); a = q.pin("U1002", o, unit); q.at(rs, 1, a[0] + 10.16, y, {1: L, 2: R}); q.w(a, (rs, 1)); b = q.pin(rs, 2); q.w(b, (b[0] + 20.32, y)); q.end(sig + "5", b[0] + 20.32, y); q.p(tp, b[0] + 7.62, y - 5.08); q.w((tp, 1), (b[0] + 7.62, y))
    X3 = X + 127.0; q.p("U1002", X3, Y + 7.62, unit=4); q.ts("U1002", "11 12 13", unit=4); q.p("U1002", X3, Y + 45.72, unit=5); q.ts("U1002", "7 14", unit=5); q.p("C1003", X3 + 22.86, Y + 45.72); q.ts("C1003", "1 2")
    X4 = X3 + 27.94; q.at("R1010", 1, X4 + 10.16, Y + 10.16, {1: U, 2: DN}); q.t("R1010", 1); m = q.pin("R1010", 2); q.at("R1011", 1, X4 + 10.16, m[1] + 7.62, {1: U, 2: DN}); q.w(m, ("R1011", 1)); q.t("R1011", 2); q.w((X4 + 10.16, m[1] + 2.54), (X4 + 25.4, m[1] + 2.54)); q.end("SER_RB", X4 + 25.4, m[1] + 2.54)
    s.note("74AHCT125 erkennt 3,3-V-Pegel und hat keine Klemmdiode nach +5V: Ohne 24 V speist der Pico die 5-V-Schiene nicht zurück.\nPull-downs 4,7 kOhm wegen Erratum E9 des RP2350. SER_RB liest die Kette zur Kontrolle zurück.", X, Y + 91.44, 1.27); s.block_end()
    # ---- ADC
    s.block_start("12-BIT-ADC FÜR DURCHGANGSTEST UND HEAD (D3)"); X, Y = 330.2, 101.6; q.p("U1003", X, Y); q.ts("U1003", "1 2 3 4 5 6 7 8 10 11 12 13", 2.54); q.ts("U1003", "9 14 16"); q.t("U1003", 15, 5.08); q.p("C1004", X + 40.64, Y + 20.32); q.ts("C1004", "1 2"); q.p("R1020", X + 58.42, Y + 20.32); q.ts("R1020", "1 2")
    s.note("Referenz ist +3V3A, dieselbe Spannung erzeugt VTEST. Der Messwert ist damit unabhängig von der Versorgung (D4).\nFirmware: Kurzschluss-Abgleich und Differenz beider Prüfspitzen.", X - 38.1, Y + 35.56, 1.27); s.block_end()
    # ---- Ueberstrom
    s.block_start("ÜBERSTROMSPEICHER FÜR DIE ÜBERBRÜCKUNG (M5)"); X, Y = 330.2, 254.0; X = round(X / 1.27) * 1.27
    q.at("R1012", 1, X, Y, {1: U, 2: DN}); q.t("R1012", 1); m = q.pin("R1012", 2); yr = m[1] + 2.54; q.at("R1013", 1, X, yr + 5.08, {1: U, 2: DN}); q.w(m, ("R1013", 1)); q.t("R1013", 2); q.w((X, yr), (X + 38.1, yr)); s.label("OC_REF", X + 38.1, yr); hang(q, "C1007", X + 12.7, yr); q.t("C1007", 2); q.p("TP1006", X + 25.4, yr - 5.08); q.w(("TP1006", 1), (X + 25.4, yr))
    Xc = X + 86.36
    for i, (A, rin, cin, plus, minus, out, cu, rpu, coc, u, clr, dd, ck, st, qq, nq, tp) in enumerate((("A", "R1014", "C1008", "3", "2", "1", 1, "R1016", "C1010", 1, "1", "2", "3", "4", "5", "6", "TP1007"), ("B", "R1015", "C1009", "5", "6", "7", 2, "R1017", "C1011", 2, "13", "12", "11", "10", "9", "8", "TP1008"))):
        y = Y + 71.12 * i; pp = q.s.lib.get(spec.PARTS["U1004"][0]).find_pin(plus, cu); q.at("U1004", plus, Xc, y, unit=cu, rot=0); q.t("U1004", plus, unit=cu); n = q.pin("U1004", minus, cu); q.w(n, (Xc - 7.62, n[1]), (Xc - 7.62, n[1] + 7.62)); yn = n[1] + 7.62
        q.at(rin, 2, Xc - 20.32, yn, {2: R, 1: L}); q.w((rin, 2), (Xc - 7.62, yn)); q.t(rin, 1, 5.08); hang(q, cin, Xc - 12.7, yn); q.t(cin, 2); o = q.pin("U1004", out, cu); xf = o[0] + 63.5
        q.w(o, (xf, o[1])); s.label(f"OC_{A}_N", o[0] + 2.54, o[1]); q.p(f"TP101{cu}", o[0] + 13.97, o[1] - 5.08); q.w((f"TP101{cu}", 1), (o[0] + 13.97, o[1])); xr = o[0] + 20.32; q.at(rpu, 2, xr, o[1] - 5.08, {2: DN, 1: U}); q.w((rpu, 2), (xr, o[1])); q.t(rpu, 1); hang(q, coc, o[0] + 35.56, o[1]); q.t(coc, 2)
        q.at("U1005", clr, xf, o[1] - 10.16, unit=u, rot=0); c = q.pin("U1005", clr, u); q.w((xf, o[1]), c); q.t("U1005", dd, 5.08, unit=u); q.t("U1005", ck, 10.16, unit=u); q.t("U1005", st, unit=u); q.t("U1005", nq, unit=u); a = q.pin("U1005", qq, u); q.w(a, (a[0] + 25.4, a[1])); q.end(f"BYP_EN_{A}", a[0] + 25.4, a[1]); q.p(tp, a[0] + 12.7, a[1] - 5.08); q.w((tp, 1), (a[0] + 12.7, a[1]))
    yp = Y + 152.4; q.p("U1004", X + 5.08, yp, unit=3); q.ts("U1004", "4 8", unit=3); q.p("C1005", X + 20.32, yp); q.ts("C1005", "1 2"); q.p("U1005", X + 50.8, yp, unit=3); q.ts("U1005", "7 14", unit=3); q.p("C1006", X + 73.66, yp); q.ts("C1006", "1 2"); q.p("R1019", X + 99.06, yp); q.t("R1019", 1); q.t("R1019", 2)
    s.note("Schwelle 98 mV = 0,49 A am 10-mOhm-Shunt (Verstärkung 20). Die Schwelle streut mit dem Offset des LM393 um 25 mA.\nÜberstrom wirkt auf den Rücksetzeingang und hat Vorrang. Nur eine steigende Flanke von BYP_RST gibt die Überbrückung wieder zum Öffnen frei.\nC1010 und C1011 halten den Speicher nach dem Einschalten zurückgesetzt: Die Überbrückung bleibt geschlossen.", X, yp + 25.4, 1.27); s.block_end()
    # ---- Freigabe
    s.block_start("FREIGABE DER RELAISTREIBER (S3, S5, S6)"); X, Y = 50.8, 381.0
    q.at("R1009", 1, X + 111.76, Y, {1: U, 2: DN}); q.t("R1009", 1); g = q.pin("R1009", 2); y = g[1] + 5.08; q.at("Q1001", 3, X + 111.76, y + 5.08, {3: U, 2: DN, 1: L}); q.w(g, ("Q1001", 3)); q.w((X + 111.76, y), (X + 137.16, y)); q.end("G_N", X + 137.16, y); q.p("TP1002", X + 124.46, y - 5.08); q.w(("TP1002", 1), (X + 124.46, y))
    s2 = q.pin("Q1001", 2); q.at("Q1002", 3, s2[0], s2[1] + 20.32, {3: U, 2: DN, 1: L}); q.w(s2, ("Q1002", 3)); s.label("G_MID", s2[0], s2[1] + 15.24, angle=90); q.t("Q1002", 2)
    gate = q.pin("Q1001", 1); q.w((X, gate[1]), gate); q.end("OUT_EN", X, gate[1], L); hang(q, "R1005", X + 12.7, gate[1]); q.t("R1005", 2); g2 = q.pin("Q1002", 1); q.at("U1006", "5", g2[0] - 27.94, g2[1], unit=1, rot=0); q.w(("U1006", 5), g2); q.p("TP1010", g2[0] - 12.7, g2[1] - 5.08); q.w(("TP1010", 1), (g2[0] - 12.7, g2[1])); s.label("COIL_LATCH", g2[0] - 25.4, g2[1])
    ck = q.pin("U1006", 3, 1); q.w((X + 30.48, gate[1]), (X + 30.48, ck[1]), ck); q.ts("U1006", "1 2 4 6", unit=1); yq = q.pin("Q1002", 2)[1] + 35.56
    q.p("U1006", X + 20.32, yq, unit=2); q.ts("U1006", "8 9 10 11 12 13", unit=2); q.p("U1006", X + 58.42, yq, unit=3); q.ts("U1006", "7 14", unit=3); q.p("C1012", X + 81.28, yq); q.ts("C1012", "1 2")
    s.note("G_N ist nur aktiv, wenn OUT_EN ansteht und U1006 gesetzt ist. R1009 sperrt die Treiber bei Reset, beim Flashen und ohne Pico.\nFällt VCOIL aus (Not-Halt), löscht VCOIL_OK den Speicher. Erst eine neue Flanke von OUT_EN gibt wieder frei.\nDamit ziehen die Relais nach dem Lösen des Not-Halts nicht von selbst an, auch wenn die Firmware hängt.", X, yq + 22.86, 1.27); s.block_end()
    s.arrange(); return s
def driver(d):
    s = d.sheet("driver.kicad_sch", "Relaistreiber", paper="auto", comment="Schieberegister-Kette aus sechs TPIC6B595"); q = D(s)
    s.block_start("SCHIEBEREGISTER-KETTE MIT 48 AUSGÄNGEN (S2, S3)"); X, Y = 76.2, 76.2
    for i in range(6):
        u, x, y = f"U110{i+1}", X + 111.76 * (i % 3), Y + 71.12 * (i // 3); q.p(u, x, y); q.ts(u, "3 13 12 9 18", 5.08); q.t(u, 8, 2.54); q.t(u, 2)
        for k in "4 5 6 7 14 15 16 17".split(): q.t(u, k, 5.08)
        gs = [q.pin(u, k) for k in ("10", "11", "19")]; yv = gs[0][1] + 2.54; [q.w(p, (p[0], yv)) for p in gs]; q.w(*[(p[0], yv) for p in gs]); q.w((gs[1][0], yv), (gs[1][0], yv + 2.54)); s.power("GND", gs[1][0], yv + 2.54); q.ts(u, "1 20"); q.p(f"C110{i+1}", x + 22.86, y - 20.32 + 2.54, rot=0); q.ts(f"C110{i+1}", "1 2")
    q.p("C1107", X + 111.76 * 3 - 20.32, Y); q.ts("C1107", "1 2")
    s.note("Die internen Klemmdioden (50 V) der Treiber übernehmen den Abschaltstrom der Spulen, die Relais fallen dadurch schnell ab.\nJe Leistungsrelais arbeiten zwei Ausgänge parallel. Das senkt den Spannungsabfall auf 0,23 V bei 125 °C, damit bleibt Reserve zur Anzugsspannung.\nK801 braucht 0,19 A und hängt deshalb an fünf Ausgängen (Pins 4, 5, 6, 16 und 17 von U1106).\nG_N und RCK liegen an allen Bausteinen. SRCLR bleibt inaktiv, die Firmware schiebt vor der Freigabe 48 Nullen.", X - 25.4, Y + 114.3, 1.27); s.block_end(); s.arrange(); return s
def lan(d):
    s = d.sheet("lan.kicad_sch", "LAN", paper="auto", comment="W5500 mit isolierter Netzwerkbuchse"); q = D(s)
    s.block_start("ETHERNET-CONTROLLER W5500 (S1, S7)"); X, Y = 101.6, 116.84; q.p("U1201", X, Y)
    q.ts("U1201", "32 33 34 35 36 37", 5.08); q.ts("U1201", "43 44 45 38 39 40 41 42 7 12 13 46 47 18 24 26"); q.t("U1201", 23)
    q.t("U1201", 4, 7.62); q.t("U1201", 28)
    ga, gb = q.pin("U1201", 3), q.pin("U1201", 29); yg = ga[1] + 2.54; q.w(ga, (ga[0], yg)); q.w(gb, (gb[0], yg)); s.wire((gb[0], yg), (ga[0], yg)); s.wire((gb[0], yg), (gb[0], yg + 2.54)); s.power("GND", gb[0], yg + 2.54)
    q.ts("U1201", "1 2 5 6 25 27", 5.08); yb = q.pin("U1201", 22)[1]
    for k, ref, dx in ((22, "C1204", 17.78), (20, "C1203", 33.02), (10, "R1202", 48.26)):
        p = q.pin("U1201", k); q.at(ref, 1, p[0] + dx, yb + 7.62, {1: U, 2: DN}); q.w(p, (p[0] + dx, p[1]), (ref, 1)); q.t(ref, 2)
    s.label("LAN_1V2", q.pin("U1201", 22)[0] + 2.54, yb); q.p("TP1202", X + 81.28, yb); q.t("TP1202", 1)
    xq, yq = X - 63.5, Y + 12.7; q.at("Y1201", 1, xq - 3.81, yq, {1: L, 3: R}); y1, y3 = q.pin("Y1201", 1), q.pin("Y1201", 3); xa, xb = y1[0] - 10.16, y3[0] + 10.16; yt = yq - 15.24
    q.at("R1201", 1, xq - 3.81, yt, {1: L, 2: R}); q.w(y1, (xa, yq), (xa, yt), ("R1201", 1)); q.w(y3, (xb, yq), (xb, yt), ("R1201", 2))
    for x, nn in ((xa, "LAN_XI"), (xb, "LAN_XO")): q.w((x, yt), (x, yt - 5.08)); q.end(nn, x, yt - 5.08, U)
    q.ts("U1201", "30 31", 5.08)
    for c, x in (("C1201", xa), ("C1202", xb)): hang(q, c, x, yq); q.t(c, 2)
    for k in (2, 4):
        if k == 2 or q.pin("Y1201", 4) != q.pin("Y1201", 2): q.t("Y1201", k)
    q.p("R1210", X - 50.8, Y - 30.48); q.ts("R1210", "1 2", 2.54)
    s.note("Beschaltung nach WIZnet-Referenz W5500 V1.1.0 mit Übertrager in der Buchse. PMODE offen = automatische Aushandlung.\nRST hat einen internen Pull-up. Der Pico liefert 3,3 V: W5500 typisch 132 mA, zulässig sind 300 mA.\nABWEICHUNG A1: W5500 direkt auf der Platine statt W5500-EVB-Pico2.", X - 76.2, Y + 58.42, 1.27); s.block_end()
    s.block_start("NETZWERKBUCHSE, SCHIRM GETRENNT VON GND (S7)"); X, Y = 304.8, 101.6; q.p("J1201", X, Y); q.ts("J1201", "1 2 3 4 5 6", 5.08); q.t("J1201", 7); p = q.pin("J1201", 12); q.w(p, (p[0] + 2.54, p[1]), (p[0] + 2.54, p[1] - 5.08)); s.power("+3V3", p[0] + 2.54, p[1] - 5.08)
    p = q.pin("J1201", 9); q.w(p, (p[0] + 2.54, p[1]), (p[0] + 2.54, p[1] - 2.54)); s.power("+3V3", p[0] + 2.54, p[1] - 2.54)
    for k, r in ((11, "R1209"), (10, "R1208")): p = q.pin("J1201", k); q.at(r, 2, p[0] + 15.24, p[1], {2: L, 1: R}); q.w(p, (r, 2)); q.t(r, 1, 5.08)
    a, b = q.pin("J1201", 8), q.pin("J1201", "SH"); ys = a[1] + 5.08; q.w(a, (a[0], ys)); q.w(b, (b[0], ys)); q.at("C1215", 2, b[0] + 12.7, ys + 5.08, {2: U, 1: DN}); s.wire((a[0], ys), (b[0], ys), (b[0] + 12.7, ys)); q.w((b[0] + 12.7, ys), ("C1215", 2)); q.t("C1215", 1); q.rflag(b[0] + 7.62, ys); s.wire((a[0], ys), (a[0], ys + 2.54)); s.power("mux:SHIELD_LAN", a[0], ys + 2.54)
    s.note("HR911105A: Übertrager mit 1,5 kV Isolation. Der Schirm liegt nur über 1 nF / 2 kV an GND.\nDas Datenblatt empfiehlt den Schirm an GND. Wegen S7 wird bewusst davon abgewichen.", X - 27.94, Y + 35.56, 1.27); s.block_end()
    s.block_start("ESD-SCHUTZ AN DER BUCHSE"); X, Y = 304.8, 330.2
    for i in range(4): r = f"D120{i + 1}"; h, u = (2, 1) if i == 0 else (1, 2); q.at(r, h, X + 20.32 * i, Y, {h: U, u: DN}); q.t(r, h, 5.08); q.t(r, u)   # D1201 liegt umgekehrt, damit sich die Umrisse auf der Platine nicht beruehren (Diode ist bidirektional)
    s.note("Je Leitung eine Diode mit 0,4 pF direkt an der Buchse. 5,5 V Sperrspannung liegen über den 4,7 V\nder Sendeleitungen bei 10 Mbit/s (3,3 V am Mittelabgriff plus 1,4 V Hub).", X - 7.62, Y + 25.4, 1.27); s.block_end()
    s.block_start("ABSCHLUSS UND ANKOPPLUNG"); X, Y = 304.8, 203.2
    for r, x in (("R1203", X), ("R1204", X + 15.24)): q.at(r, 1, x, Y + 5.08, {1: U, 2: DN}); q.w((x, Y), (r, 1)); q.t(r, 2, 5.08)
    xt = X + 35.56; q.at("R1207", 1, xt, Y + 5.08, {1: U, 2: DN}); q.w((xt, Y), ("R1207", 1)); s.wire((X, Y), (X + 15.24, Y), (xt, Y)); s.wire((X, Y), (X, Y - 2.54)); s.power("mux:+3V3_LAN", X, Y - 2.54); m = q.pin("R1207", 2); q.at("C1211", 1, xt, m[1] + 7.62, {1: U, 2: DN}); q.w(m, ("C1211", 1)); q.t("C1211", 2); q.w((xt, m[1] + 2.54), (xt + 5.08, m[1] + 2.54)); q.end("LAN_TCT", xt + 5.08, m[1] + 2.54)
    xr = X + 78.74
    for r, c, x, nn in (("R1205", "C1213", xr, "N"), ("R1206", "C1214", xr, "P")):
        y = Y if nn == "N" else Y + 38.1; s.wire((x - 7.62, y), (x + 17.78, y)); q.end("LAN_RXC_" + nn, x - 7.62, y, L); q.at(c, 1, x + 17.78, y, {1: L, 2: R}); q.t(c, 2, 5.08)
    q.at("R1205", 1, xr + 5.08, Y + 5.08, {1: U, 2: DN}); q.w((xr + 5.08, Y), ("R1205", 1)); q.at("R1206", 1, xr + 5.08, Y + 33.02, {1: DN, 2: U}); q.w((xr + 5.08, Y + 38.1), ("R1206", 1)); q.w(("R1205", 2), ("R1206", 2)); yc = Y + 17.78; q.at("C1212", 1, xr + 25.4, yc + 2.54, {1: U, 2: DN}); q.w((xr + 5.08, yc), (xr + 25.4, yc), ("C1212", 1)); q.w((xr + 25.4, yc), (xr + 33.02, yc)); q.end("LAN_RCT", xr + 33.02, yc); q.t("C1212", 2); s.block_end()
    s.block_start("VERSORGUNG 3,3 V FÜR DAS LAN"); X, Y = 50.8, 254.0; s.wire((X, Y), (X + 38.1, Y)); s.power("+3V3", X, Y); hang(q, "C1217", X + 7.62, Y); hang(q, "C1216", X + 22.86, Y); q.t("C1217", 2); q.t("C1216", 2); q.at("FB1201", 1, X + 38.1, Y, {1: L, 2: R}); f = q.pin("FB1201", 2); xe = f[0] + 111.76; q.w(f, (xe, Y)); s.power("mux:+3V3_LAN", xe, Y)
    for i, c in enumerate(("C1210", "C1205", "C1206", "C1207", "C1208", "C1209")): hang(q, c, f[0] + 10.16 + 15.24 * i, Y); q.t(c, 2)
    q.rflag(f[0] + 5.08, Y); q.p("TP1201", f[0] + 101.6, Y - 5.08); q.w(("TP1201", 1), (f[0] + 101.6, Y)); s.block_end(); s.arrange(); return s
