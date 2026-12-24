from dh import *
KW = dict(rot=270)
def hang(q, ref, x, y, pin=1, gap=5.08, other=2):
    """Zweipoliges Bauteil an eine waagerechte Leitung haengen; gibt das untere Ende zurueck."""
    q.at(ref, pin, x, y + gap, {pin: U, other: DN}); q.w((x, y), (ref, pin)); return q.pin(ref, other)
def led(q, x, y, net_a, r, ld, dd, end):
    """Anzeige: Versorgung - Widerstand - LED - Diode - Relaisausgang, waagerecht."""
    q.at(r, 1, x, y, {1: L, 2: R}); q.t(r, 1); a = q.pin(r, 2); q.at(ld, 2, a[0] + 7.62, y, {2: L, 1: R}); q.w(a, (ld, 2)); c = q.pin(ld, 1); q.at(dd, 2, c[0] + 7.62, y, {2: L, 1: R}); q.w(c, (dd, 2)); q.t(dd, 1, 5.08)
def power(d, h, A):
    s = d.sheet(f"power{A}.kicad_sch", f"Leistungspfad {A}", paper="auto", comment="Sicherung, Trennrelais, Halbleiterschalter, Shunts und Überbrückung"); q = D(s)
    r = lambda t, k: f"{t}{h}{k:02d}"; n = lambda x: f"P{A}_{x}"
    s.block_start(f"LEISTUNGSPFAD PSU-{A} ZUM PRÜFLING (M1 BIS M9, L4)"); X, Y = 50.8, 76.2; yg = Y + 33.02
    J1, F1, K1, Q1, RS, K2, J3 = r("J", 1), r("F", 1), r("K", 1), r("Q", 1), r("R", 3), r("K", 2), r("J", 3)
    q.po(J1, X, Y, {1: R}); a = q.pin(J1, 2); Y = a[1]; b = q.pin(J1, 1); q.at(F1, 1, a[0] + 25.4, Y, {1: L, 2: R}); q.w(a, (F1, 1)); s.label(n("IN"), a[0] + 10.16, Y); xf = q.pin(F1, 2)[0]
    xs = [xf + 12.7, xf + 30.48, xf + 48.26, xf + 71.12, xf + 86.36]; q.at(K1, 1, xs[4] + 30.48, Y, **q.orient(K1, {1: L, 2: L, 3: R, 5: R})); q.w((F1, 2), (K1, 1)); s.label(n("F"), xf + 2.54, Y)
    bot = [hang(q, r("D", 1), xs[0], Y), hang(q, r("C", 1), xs[1], Y), hang(q, r("C", 2), xs[2], Y)]
    m = hang(q, r("R", 1), xs[3], Y); q.at(r("R", 2), 1, xs[3], m[1] + 5.08, {1: U, 2: DN}); q.w(m, (r("R", 2), 1)); bot.append(q.pin(r("R", 2), 2))
    J2 = r("J", 2); q.at(J2, 1, xs[4] + 5.08, Y + 12.7, rot=0); j1, j2 = q.pin(J2, 1), q.pin(J2, 2); q.w((xs[4], Y), (xs[4], j1[1]), j1); q.w(j2, (xs[4], j2[1]), (xs[4], yg))
    xj = b[0] + 10.16; q.w(b, (xj, b[1]), (xj, yg)); xl = [xj] + xs
    for e in bot: q.w(e, (e[0], yg))
    s.wire(*[(x, yg) for x in xl]); s.wire((xs[1], yg), (xs[1], yg + 5.08)); s.power("mux:PGND", xs[1], yg + 5.08)
    q.t(K1, 2, 5.08); q.t(K1, 5, 5.08); q.t(K1, 4)
    k3 = q.pin(K1, 3); y = k3[1]; q.at(Q1, 2, k3[0] + 25.4, y, {2: L, 3: R, 1: DN}); q.w(k3, (Q1, 2)); s.label(n("SW"), k3[0] + 7.62, y); g = q.pin(Q1, 1); q.t(Q1, 1, 7.62)
    sx = q.pin(Q1, 3)[0]; xd2, xt, xk = sx + 12.7, sx + 27.94, sx + 43.18; q.at(RS, 1, xk + 7.62, y, {1: L, 2: R}); q.w((Q1, 3), (RS, 1)); s.label(n("S"), sx + 2.54, y)
    e = hang(q, r("D", 2), xd2, y); q.w(e, (xd2, e[1] + 5.08)); s.power("mux:PGND", xd2, e[1] + 5.08); q.p(r("TP", 1), xt, y - 5.08); q.w((r("TP", 1), 1), (xt, y))
    # INA240 links unter dem Shunt, Eingaenge nach rechts
    U1 = r("U", 1); pm = q.pin(RS, 2); xm = pm[0] + 5.08; q.at(U1, 2, xk - 7.62, y + 40.64, rot=0, mirror="y"); ip, im = q.pin(U1, 2), q.pin(U1, 3); q.w((xk, y), (xk, ip[1]), ip); q.w((xm, y), (xm, im[1]), im)
    q.t(U1, 5); gs = sorted(q.pin(U1, k) for k in (1, 6, 7)); yv = gs[0][1] + 2.54; [q.w(p, (p[0], yv)) for p in gs]; q.w(*[(p[0], yv) for p in gs]); q.w((gs[1][0], yv), (gs[1][0], yv + 2.54)); s.power("GND", gs[1][0], yv + 2.54); o = q.pin(U1, 8); xo = o[0] - 10.16; q.at(r("R", 4), 1, xo - 15.24, o[1], {1: R, 2: L}); q.w(o, (r("R", 4), 1)); q.t(r("R", 4), 2, 5.08); q.p(r("TP", 4), xo - 5.08, o[1] - 5.08); q.w((r("TP", 4), 1), (xo - 5.08, o[1]))
    q.w((xo, o[1]), (xo, o[1] + 10.16), (xo - 5.08, o[1] + 10.16)); q.end(f"IS{A}_RAW", xo - 5.08, o[1] + 10.16, L); q.p(r("C", 3), xm + 17.78, y + 45.72); q.ts(r("C", 3), "1 2")
    # Messpfad 10 Ohm, Ueberbrueckung, Dioden
    xr = xm + 27.94; q.at(K2, 1, xr + 20.32, y, **q.orient(K2, {1: L, 2: L, 3: R, 5: R})); q.w(pm, (K2, 1)); s.label(n("M"), xm + 2.54, y); q.p(r("TP", 6), xm + 15.24, y - 5.08); q.w((r("TP", 6), 1), (xm + 15.24, y)); k4 = q.pin(K2, 4); xe = k4[0] + 20.32
    q.t(K2, 2, 5.08); q.t(K2, 5, 5.08); q.t(K2, 3); rows = [y + d2 for d2 in (17.78, 27.94, 38.1, 48.26)]; xc = (xr + xe) / 2; xc = round(xc / 2.54) * 2.54
    for (p1, p2), yy in zip(((r("R", 5), r("R", 6)), (r("R", 7), r("R", 8))), rows):
        q.at(p1, 2, xc - 5.08, yy, {1: L, 2: R}); q.at(p2, 1, xc + 5.08, yy, {1: L, 2: R}); q.w((p1, 2), (p2, 1)); q.w((xr, yy), (p1, 1)); q.w((p2, 2), (xe, yy))
    for dd, pl, yy in ((r("D", 3), 2, rows[2]), (r("D", 4), 1, rows[3])):
        pr = 3 - pl; q.at(dd, pl, xc - 3.81, yy, {pl: L, pr: R}); q.w((xr, yy), (dd, pl)); q.w((dd, pr), (xe, yy))
    q.w((xr, y), *[(xr, v) for v in rows], (xr, rows[3] + 10.16)); q.w(k4, (xe, k4[1]), *[(xe, v) for v in rows], (xe, rows[3] + 10.16))
    for rr, x in ((r("R", 9), xr), (r("R", 10), xe)): q.at(rr, 1, x, rows[3] + 10.16, {1: U, 2: DN}); q.t(rr, 2, 5.08)
    q.at(J3, 2, xe + 30.48, k4[1], rot=0, mirror="x"); q.w((xe, k4[1]), (J3, 2)); s.label(n("OUT"), xe + 5.08, k4[1]); g3 = q.pin(J3, 1)
    assert g3[1] > k4[1]; q.w(g3, (g3[0] - 5.08, g3[1]), (g3[0] - 5.08, g3[1] + 7.62)); s.power("mux:PGND", g3[0] - 5.08, g3[1] + 7.62); q.p(r("TP", 5), g3[0] + 2.54, g3[1] + 17.78); q.t(r("TP", 5), 1)
    vin = "8 V / 5 A" if A == "A" else "30 V / 2 A"
    s.note(f"Bereich {vin}. {F1} ({'6,3 A' if A == 'A' else '2,5 A'} träge) schützt Leitungen und Kontakte, nicht den Prüfling.\n"
           "Im Betrieb zeigt der 10-mOhm-Shunt mit INA240A1 0,2 V/A am Oszilloskop. Im Ruhestrombereich öffnet die Überbrückung und 10 Ohm liegen im Pfad.\n"
           "M2/M3: Schutzdiode und INA240 liegen vor dem 10-Ohm-Shunt, ihr Eigenstrom verfälscht die Ruhestrommessung nicht.\n"
           "Die Dioden parallel zu 10 Ohm tragen den Strom, bis die Überbrückung geschlossen ist. Stromlos ist sie geschlossen.\n"
           "1 kOhm je Abgriff begrenzt den Strom, falls eine Multimeter-Leitung gegen GND kommt. Fehler bei 10 MOhm: 0,02 %.", X, yg + 22.86, 1.27)
    s.block_end()
    # ------------------------------------------------ Gate-Versorgung und Treiber
    s.block_start(f"GATE-TREIBER {A} MIT ISOLIERTER 12-V-VERSORGUNG (M6)"); X, Y = 50.8, 254.0; U2, U3 = r("U", 2), r("U", 3)
    q.at(U2, 2, X + 30.48, Y, rot=0); v, g = q.pin(U2, 2), q.pin(U2, 1); xv = X + 10.16; q.w((xv, Y), v); s.power("mux:VCOIL", xv, Y); q.w(g, (xv, g[1]))
    q.p(r("C", 4), X - 5.08, Y + 2.54); q.ts(r("C", 4), "1 2"); s.power("GND", xv, g[1])
    p, z = q.pin(U2, 4), q.pin(U2, 3); xb = [p[0] + 10.16 + 15.24 * i for i in range(4)]; ys = Y + 43.18; xd = p[0] + 129.54
    for ref, x in ((r("C", 5), xb[1]), (r("R", 11), xb[2]), (r("D", 5), xb[3])): e = hang(q, ref, x, Y); q.w(e, (x, ys))
    q.p(r("TP", 3), xb[0], Y - 5.08); q.w((r("TP", 3), 1), (xb[0], Y)); s.label(n("12V"), xb[0] + 2.54, Y)
    q.at(U3, 1, xd - 35.56, Y + 10.16, rot=0); c4, e3 = q.pin(U3, 4), q.pin(U3, 3); xc = c4[0] + 5.08; q.w(p, (xc, Y), (xc, c4[1]), c4); q.at(r("R", 12), 2, q.pin(U3, 1)[0] - 2.54, Y + 10.16, {2: R, 1: L}); q.w((r("R", 12), 2), (U3, 1)); q.t(r("R", 12), 1); q.t(U3, 2, 5.08)
    yd = e3[1]; xq = xc + 12.7; q.w(z, (p[0] + 5.08, z[1]), (p[0] + 5.08, ys)); ye = ys + 2.54 * 6; xgate = xq + 60.96
    q.w(e3, (xq, yd)); s.label(n("D"), xc + 2.54, yd); e = hang(q, r("R", 13), xq, yd, gap=5.08); q.w(e, (e[0], ys))
    y1, y2 = yd - 12.7, yd - 25.4; q.w((xq, yd), (xq, y1), (xq, y2)); q.at(r("R", 14), 1, xq + 10.16, yd, {1: L, 2: R}); q.w((xq, yd), (r("R", 14), 1)); q.w((r("R", 14), 2), (xgate, yd))
    for jp, rr, yy in ((r("JP", 1), r("R", 15), y1), (r("JP", 2), r("R", 16), y2)):
        q.at(jp, 1, xq + 10.16, yy, {1: L, 2: R}); q.w((xq, yy), (jp, 1)); q.at(rr, 1, q.pin(jp, 2)[0] + 10.16, yy, {1: L, 2: R}); q.w((jp, 2), (rr, 1)); q.w((rr, 2), (xgate, yy))
    q.w((xgate, y2), (xgate, y1), (xgate, yd)); xz = xgate + 45.72; q.w((xgate, yd), (xgate + 60.96, yd)); s.label(n("G"), xgate + 60.96, yd); q.p(r("TP", 2), xgate + 7.62, yd - 5.08); q.w((r("TP", 2), 1), (xgate + 7.62, yd))
    e = hang(q, r("D", 6), xz, yd); q.w(e, (xz, ys)); Q3 = r("Q", 3); xp = xgate + 22.86; e = hang(q, r("D", 11), xp, yd, pin=2, gap=2.54, other=1); q.at(Q3, 2, xp, e[1] + 2.54, {1: L, 2: U, 3: DN}); q.w(e, (Q3, 2)); q.w((Q3, 3), (xp, ys)); q.t(Q3, 1, 5.08)
    q.w((p[0] + 5.08, ys), *[(x, ys) for x in xb[1:]], (xq, ys), (xp, ys), (xz, ys), (xgate + 60.96, ys)); s.label(n("S"), xgate + 60.96, ys)
    s.note("Einschaltzeit nach M6: offene Brücken etwa 100 µs, JP1 etwa 30 µs, JP1 und JP2 etwa 10 µs. SPICE: höchstens 50 K Erwärmung im Chip und 44 % der SOA bei 30 V.\n"
           "Q3 entlädt das Gate beim Abschalten in 10 µs und hält es fest, wenn K_PSU auf den geladenen Elko schließt. D11 schützt die Basis-Emitter-Strecke von Q3.\n"
           "R11 stellt die Mindestlast des Wandlers sicher, D5 begrenzt seine Leerlaufspannung. Not-Halt nimmt U2 und U3 die Versorgung: Der Schalter sperrt.", X, ys + 12.7, 1.27)
    s.block_end()
    # ------------------------------------------------ Relaisansteuerung
    s.block_start(f"ANZEIGE UND ÜBERSTROMSCHUTZ DER ÜBERBRÜCKUNG {A} (M5, E12)"); X, Y = 50.8, 375.92
    led(q, X, Y, "VCOIL", r("R", 17), r("D", 7), r("D", 9), None); led(q, X, Y + 20.32, "VCOIL", r("R", 18), r("D", 8), r("D", 13), None)
    X2 = X + 101.6; q.at(r("Q", 2), 3, X2, Y + 5.08, {3: U, 2: DN, 1: L}); d3 = q.pin(r("Q", 2), 3); q.w(d3, (X2, Y)); q.t(r("Q", 2), 2, 5.08); g = q.pin(r("Q", 2), 1); q.w(g, (g[0] - 12.7, g[1])); q.end(f"BYP_EN_{A}", g[0] - 12.7, g[1], L); e = hang(q, r("R", 19), g[0] - 5.08, g[1]); q.t(r("R", 19), 2)
    q.at(r("D", 10), 2, X2 + 15.24, Y, {2: L, 1: R}); q.w((X2, Y), (r("D", 10), 2)); s.label(n("BK"), X2 + 2.54, Y); c = q.pin(r("D", 10), 1); q.at(r("D", 12), 1, c[0] + 7.62, Y, {1: L, 2: R}); q.w(c, (r("D", 12), 1)); q.t(r("D", 12), 2)
    s.note(f"BYP_EN_{A} kommt aus dem Überstromspeicher. Bei mehr als 0,5 A sperrt Q2, das Relais fällt ab und die Überbrückung schließt, auch ohne Firmware.\n"
           "D10 und D12 begrenzen die Abschaltspannung auf etwa 21 V und halten den Abfall kurz. Q2 verträgt 30 V.\nDie Dioden in Reihe zu den LEDs schützen sie vor der Abschaltspannung der Relais.", X, Y + 40.64, 1.27)
    s.block_end(); s.arrange(); return s
def load(d):
    s = d.sheet("load.kicad_sch", "Lastpfad", paper="auto", comment="Laststrecke bis 30 V / 8 A und Verbindung der Massen"); q = D(s)
    s.block_start("LASTPFAD 30 V / 8 A (L1 BIS L4)"); X, Y = 50.8, 76.2; q.po("J801", X, Y, {1: R}); a, b = q.pin("J801", 2), q.pin("J801", 1); Y = a[1]; yg = Y + 25.4
    q.at("F801", 1, a[0] + 25.4, Y, {1: L, 2: R}); q.w(a, ("F801", 1)); s.label("LD_IN", a[0] + 10.16, Y); xf = q.pin("F801", 2)[0]; xd, xt = xf + 12.7, xf + 30.48; q.at("K801", 14, xf + 60.96, Y, **q.orient("K801", {14: L, "A1": L, 13: R, "A2": R})); q.w(("F801", 2), ("K801", 14)); s.label("LD_F", xf + 2.54, Y)
    e = hang(q, "D801", xd, Y); q.w(e, (xd, yg)); q.p("TP801", xt, Y - 5.08); q.w(("TP801", 1), (xt, Y)); q.t("K801", "A1", 5.08); q.t("K801", "A2", 5.08); k = q.pin("K801", 13)
    q.at("J802", 2, k[0] + 33.02, k[1], rot=0, mirror="x"); q.w(k, ("J802", 2)); s.label("LD_OUT", k[0] + 10.16, k[1]); g = q.pin("J802", 1); xg = g[0] - 5.08; q.w(g, (xg, g[1]), (xg, yg)); q.w(b, (b[0] + 10.16, b[1]), (b[0] + 10.16, yg), (xd, yg), (xg, yg)); s.wire((xd, yg), (xd, yg + 5.08)); s.power("mux:PGND", xd, yg + 5.08); q.rflag(xt + 12.7, yg)
    q.p("TP802", xt, yg - 5.08); q.w(("TP802", 1), (xt, yg)); s.note("K_LOAD schaltet im Betrieb stromlos: Die Firmware schaltet zuerst die Last oder den Prüfling ab.\nF801 (12 A träge, 9 A Dauerstrom) schützt Stecker, Kontakt (20 A bei 30 V DC) und Leiterbahnen.\nABWEICHUNG A10: J801 und J802 sind XT60 statt XT30. 8 A sind damit höchstens 40 % der Nennwerte.", X, yg + 15.24, 1.27); s.block_end()
    s.block_start("ANZEIGE LAST"); led(q, 50.8, 152.4, "VCOIL", "R801", "D802", "D803", None); s.block_end()
    s.block_start("VERBINDUNG PGND ZU GND (E11)"); X, Y = 165.1, 152.4; X = round(X / 1.27) * 1.27; s.wire((X, Y), (X + 20.32, Y))
    e1 = hang(q, "R802", X, Y); e2 = hang(q, "JP801", X + 20.32, Y); yb = max(e1[1], e2[1]) + 5.08; q.w(e1, (X, yb)); q.w(e2, (X + 20.32, yb)); s.wire((X, yb), (X + 20.32, yb)); s.wire((X, yb), (X, yb + 2.54)); s.power("GND", X, yb + 2.54); s.wire((X, Y), (X, Y - 5.08)); s.power("mux:PGND", X, Y - 5.08, rot=180)
    s.note("10 kOhm halten beide Massen auf gleichem Potential, führen aber keinen Laststrom.\nDie Lötbrücke bleibt offen. Der INA240 speist bis 0,25 mA nach GND, das sind an 10 kOhm\nhöchstens 4 V ohne Prüfling. Der Baustein verträgt es.", X - 10.16, yb + 15.24, 1.27); s.block_end(); s.arrange(); return s
