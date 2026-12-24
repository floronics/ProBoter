from dh import *
KW = dict(rot=270)
def probe(d, n):
    s = d.sheet(f"probe{n}.kicad_sch", f"Prüfspitze {n}", paper="auto", comment=f"Relaisbaum, Durchgangstest und HEAD-Stecker der Prüfspitze {n}")
    q = D(s); r = lambda t, k: f"{t}{n}{k:02d}"; J1, J2, J3 = r("J", 1), r("J", 2), r("J", 3); K = [None] + [r("K", k) for k in range(1, 7)]
    s.block_start(f"PRÜFSPITZE {n}: VERRIEGELTER RELAISBAUM")
    y = 60.96
    q.po(J1, 30.48, y, {1: R, 2: DN}); q.t(J1, 2)
    q.at(K[1], 3, 66.04, y, **KW); q.w((J1, 1), (K[1], 3)); s.label(f"PROBE{n}", 43.18, y)
    q.coil(K[1]); y2 = q.pin(K[1], 2)[1]
    q.at(K[2], 3, 132.08, y2, **KW); q.w((K[1], 2), (K[2], 3)); s.label(f"P{n}_A", 111.76, y2); q.coil(K[2])
    a = q.pin(K[2], 6); q.w((K[2], 3), (a[0] - 3.81, y2), (a[0] - 3.81, a[1]), a)
    y4 = q.pin(K[2], 2)[1]; q.at(K[4], 3, 187.96, y4, **KW); q.w((K[2], 2), (K[4], 3)); s.label(f"P{n}_B", 167.64, y4); q.coil(K[4]); q.t(K[2], 7)
    y5 = q.pin(K[4], 2)[1]; q.at(K[5], 3, 241.3, y5, **KW); q.w((K[4], 2), (K[5], 3)); s.label(f"P{n}_C", 223.52, y5); q.coil(K[5])
    q.t(K[4], 4, 5.08); q.ts(K[4], "5 6 7"); q.ts(K[5], "2 5 6 7"); q.t(K[5], 4, 5.08)
    # Oszilloskop
    q.t(K[1], 6); q.ts(K[1], "5"); R1 = r("R", 1); k7 = q.pin(K[1], 7); q.at(R1, 1, k7[0] + 5.08, k7[1], {1: L, 2: R}); q.w((K[1], 7), (R1, 1)); q.t(R1, 2)
    k4 = q.pin(K[1], 4); xv = 109.22; q.w(k4, (xv, k4[1]), (xv, 101.6))
    if n == 2:
        q.at(J2, 1, xv + 10.16, 101.6, {1: L, 2: DN}); q.w((xv, 101.6), (J2, 1)); q.t(J2, 2); s.label("SC2_K", xv, 91.44, angle=90)
    else:
        s.wire((xv, 101.6), (xv - 5.08, 101.6)); q.end(f"SC{n}_K", xv - 5.08, 101.6, L)
        q.at(J2, 1, 66.04, 101.6, {1: L, 2: DN}); q.t(J2, 1, 7.62); q.t(J2, 2)
    # DMM-Zweig
    D4 = q.pin(K[2], 4); q.t(K[2], 5); xd = D4[0] + 20.32; yd = 104.14
    first = K[6] if n > 2 else K[3]
    q.at(first, 3, 187.96, yd, **KW); q.w(D4, (xd, D4[1]), (xd, yd), (first, 3)); s.label(f"P{n}_D", xd + 5.08, yd); q.coil(first)
    b = q.pin(first, 6); q.w((first, 3), (b[0] - 3.81, yd), (b[0] - 3.81, b[1]), b)
    if n > 2:
        ye = q.pin(first, 2)[1]; q.at(K[3], 3, 241.3, ye, **KW); q.w((first, 2), (K[3], 3)); s.label(f"P{n}_E", 223.52, ye); q.coil(K[3]); q.t(first, 7); q.t(first, 4, 5.08); q.t(first, 5, 5.08)
        b = q.pin(K[3], 6); q.w((K[3], 3), (b[0] - 3.81, ye), (b[0] - 3.81, b[1]), b)
    for k in (2, 7, 4, 5): q.t(K[3], k, 5.08)
    nt = ["E2/E4: Ohne Spulenstrom ist die Prüfspitze von allen Geräten getrennt. K1, K2, K4 und K5 liegen in Reihe,",
          "deshalb erreicht sie immer höchstens ein Gerät. E5: K1 legt die Oszilloskop-Leitung in Ruhe über 49,9 Ohm an GND.",
          "E6: Zweiter Pol von K2, K3" + (" und " + ("K_SHI" if n == 3 else "K_SLO") if n > 2 else "") + " parallel. E3: Kontakte bis zum Multimeter höchstens " + ("0,35" if n > 2 else "0,30") + " Ohm."]
    s.note("\n".join(nt), 25.4, 129.54, 1.27)
    s.block_end()
    # Durchgangstest
    s.block_start(f"DURCHGANGSTEST DIG {n}: STROMBEGRENZER, SCHALTER, ADC-FILTER"); X0, Y = 400.05, 60.96
    Q1, Q2 = r("Q", 1), r("Q", 2); R2, R3, R4, R5, R6, R7 = [r("R", k) for k in (2, 3, 4, 5, 6, 7)]
    q.at(Q1, 2, X0 + 25.4, Y, {2: L, 3: R, 1: DN}); s.wire((X0, Y), q.pin(Q1, 2)); q.end(f"DIG{n}", X0, Y, L)
    q.at(R2, 1, X0 + 45.72, Y, {1: L, 2: R}); q.w((Q1, 3), (R2, 1)); q.at(Q2, 3, X0 + 63.5, Y, {3: L, 2: R, 1: DN}); q.w((R2, 2), (Q2, 3))
    s.label(f"DIG{n}_S1", X0 + 36.83, Y); s.label(f"DIG{n}_S2", X0 + 54.61, Y)
    for g, rr in ((Q1, R4), (Q2, R5)):
        gp = q.pin(g, 1); q.at(rr, 2, gp[0], gp[1] + 5.08, {2: U, 1: DN}); q.w(gp, (rr, 2)); q.t(rr, 1)
    D1, U1 = r("D", 1), r("U", 1); q.at(U1, 4, X0 + 99.06, Y, unit=1); q.w((Q2, 2), (U1, 4)); s.label(f"DIG{n}_L", X0 + 74.93, Y)
    q.at(D1, 3, X0 + 86.36, Y - 7.62, {1: L, 2: R, 3: DN}); q.w((D1, 3), (X0 + 86.36, Y)); q.t(D1, 1); q.t(D1, 2)
    q.t(U1, 1, 5.08); q.t(U1, 3, 5.08); S = q.pin(U1, 6); q.at(R6, 1, S[0] - 5.08, S[1] + 5.08, {1: U, 2: DN}); q.w((U1, 6), (S[0] - 5.08, S[1]), (R6, 1)); s.wire((S[0] - 5.08, S[1]), (S[0] - 10.16, S[1])); q.end(f"DIG{n}_SEL", S[0] - 10.16, S[1], L); q.t(R6, 2)
    C1 = r("C", 1); q.p(U1, X0 + 139.7, Y, unit=2); q.ts(U1, "2 5", unit=2); q.p(C1, X0 + 152.4, Y); q.ts(C1, "1 2")
    D2, C2, T = r("D", 2), r("C", 2), r("TP", 1); Y2 = Y + 50.8; q.at(R3, 1, X0 + 10.16, Y + 10.16, {1: U, 2: DN}); q.w((X0 + 10.16, Y), (R3, 1)); q.w((R3, 2), (X0 + 10.16, Y2))
    q.at(D2, 3, X0 + 22.86, Y2 - 7.62, {1: L, 2: R, 3: DN}); q.w((D2, 3), (X0 + 22.86, Y2)); q.t(D2, 1, 1.27); q.t(D2, 2); q.at(R7, 1, X0 + 35.56, Y2, {1: L, 2: R}); q.w((X0 + 10.16, Y2), (R7, 1)); s.label(f"DIG{n}_F", X0 + 25.4, Y2)
    q.at(C2, 1, X0 + 50.8, Y2 + 5.08, {1: U, 2: DN}); q.w((R7, 2), (X0 + 63.5, Y2)); q.w((X0 + 50.8, Y2), (C2, 1)); q.t(C2, 2); q.end(f"DIG{n}_ADC", X0 + 63.5, Y2); q.p(T, X0 + 58.42, Y2 - 5.08); q.w((T, 1), (X0 + 58.42, Y2))
    s.note("D1/D2: Schalter auf GND (Ruhe) = Abschluss, auf VTEST = Treiben. Reihenwiderstand 120 Ohm + 2 x 1,7 Ohm + etwa 7 Ohm.\n"
           "D5: Die Verarmungs-MOSFETs begrenzen den Strom auf (|Vth| - 0,3 V) / 120 Ohm. SPICE mit Messzweig bei +-30 V:\n16,6 mA mit Vth = -2,1 V, 18,8 mA bei 100 °C. Grenze 20 mA.\n"
           "D3: Der ADC misst an der Prüfspitze. Die Klemme liegt erst hinter K5, sonst wäre E2 verletzt. 22 kOhm begrenzen auf 1,2 mA bei 30 V.\n"
           "Filter 0,23 ms. Verlust je MOSFET bis 0,5 W: mindestens 6 cm² Kupfer am Drain. Dauerfest bis +-30 V.", X0, Y + 73.66, 1.27)
    s.block_end()
    s.block_start(f"HEAD {n} (S10)"); X1 = 700.0 + .35; R8, C3 = r("R", 8), r("C", 3); X1 = round(X1 / 1.27) * 1.27
    q.at(J3, 1, X1, Y, rot=0, mirror="y"); a, c, j, g = [q.pin(J3, k) for k in (1, 2, 3, 4)]; q.w(a, (a[0] + 5.08, a[1]), (a[0] + 5.08, a[1] - 5.08)); s.power("mux:+5V_HEAD", a[0] + 5.08, a[1] - 5.08)
    q.w(g, (g[0] + 5.08, g[1]), (g[0] + 5.08, g[1] + 5.08)); s.power("GND", g[0] + 5.08, g[1] + 5.08); q.w(c, (c[0] + 20.32, c[1]), (c[0] + 20.32, c[1] - 7.62), (c[0] + 25.4, c[1] - 7.62)); q.end(f"HEAD{n}_SW", c[0] + 25.4, c[1] - 7.62)
    q.at(R8, 1, j[0] + 33.02, j[1], {1: L, 2: R}); q.w(j, (R8, 1)); s.label(f"HEAD{n}_RSV", j[0] + 10.16, j[1])
    e = q.pin(R8, 2); q.w(e, (e[0] + 12.7, e[1])); q.end(f"HEAD{n}_ADC", e[0] + 12.7, e[1]); q.at(C3, 1, e[0] + 5.08, e[1] + 5.08, {1: U, 2: DN}); q.w((e[0] + 5.08, e[1]), (C3, 1)); q.t(C3, 2)
    s.note("Vorbereitung für einen aktiven Probe-Kopf: 5 V (PTC 0,5 A),\nSchaltausgang nach GND bis 150 mA, Reserve-Eingang zum ADC.", X1 - 5.08, Y + 25.4, 1.27)
    s.block_end(); s.arrange(); return s
