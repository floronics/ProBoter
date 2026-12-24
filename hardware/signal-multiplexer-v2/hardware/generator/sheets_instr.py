from dh import *
KW = dict(rot=270)
def relay(q, ref, x, y, l=5.08, skip=""):
    """Relais mit COM (Pin 3) auf (x, y); alle Pins ausser skip beenden."""
    q.at(ref, 3, x, y, **KW); q.coil(ref)
    for k in "2 3 4 5 6 7".split():
        if k not in skip.split(): q.t(ref, k, l)
def stage(q, u, unit, pp, pn, po, x, y, rf, cf, rg, cg):
    """Nichtinvertierende Stufe, Pluseingang auf (x, y). Gibt den Ausgang zurueck."""
    q.at(u, pp, x, y, unit=unit, rot=0, mirror="x" if q.s.lib.get(spec.PARTS[u][0]).find_pin(pp, unit)["y"] < 0 else None)
    n, o = q.pin(u, pn, unit), q.pin(u, po, unit); xf, xo = x - 2.54, o[0] + 2.54; y1, y2 = n[1] + 10.16, n[1] + 20.32
    q.w(n, (xf, n[1]), (xf, y2)); q.w(o, (xo, o[1]), (xo, y2))
    for r, yy in ((rf, y1), (cf, y2)):
        q.at(r, 1, x + 2.54, yy, {1: L, 2: R}); q.w((xf, yy), (r, 1)); q.w((r, 2), (xo, yy))
    q.at(rg, 1, xf, y2 + 5.08, {1: U, 2: DN}); q.w((xf, y2), (rg, 1)); e = q.pin(rg, 2); q.at(cg, 1, xf, e[1] + 5.08, {1: U, 2: DN}); q.w((rg, 2), (cg, 1)); q.t(cg, 2)
    return (xo, o[1])
def instr(d):
    s = d.sheet("instr.kicad_sch", "Messgeräte", paper="auto", comment="Multimeter, Generator, Vorverstärker, Strommessung am Oszilloskop, Testspannung"); q = D(s)
    # ------------------------------------------------ Vorverstaerker
    s.block_start("VORVERSTÄRKER 40 dB FÜR OSZILLOSKOP-KANAL 1 (S2)"); X, Y = 50.8, 76.2
    relay(q, "K501", X, Y, skip="4"); p4 = q.pin("K501", 4); y = p4[1]
    q.at("C501", 1, p4[0] + 30.48, y, {1: L, 2: R}); q.w(p4, ("C501", 1)); s.label("PRE_IN", p4[0] + 15.24, y); q.at("R501", 1, q.pin("C501", 2)[0] + 5.08, y, {1: L, 2: R}); q.w(("C501", 2), ("R501", 1))
    xa = q.pin("R501", 2)[0]; xi = xa + 30.48; o = stage(q, "U501", 1, "3", "2", "1", xi, y, "R503", "C502", "R504", "C503"); q.w(("R501", 2), ("U501", 3)); s.label("PRE_A", xa + 17.78, y)
    q.at("D506", 3, xa + 12.7, y - 7.62, {1: L, 2: R, 3: DN}); q.w(("D506", 3), (xa + 12.7, y)); q.t("D506", 1); q.t("D506", 2)
    q.at("R502", 1, xa + 5.08, y + 5.08, {1: U, 2: DN}); q.w((xa + 5.08, y), ("R502", 1)); q.t("R502", 2)
    q.p("TP503", o[0] + 5.08, o[1] - 5.08); q.w(("TP503", 1), (o[0] + 5.08, o[1])); xb = o[0] + 22.86; o2 = stage(q, "U501", 2, "5", "6", "7", xb, o[1], "R505", "C504", "R506", "C505"); q.w(o, (xb, o[1])); s.label("PRE_O1", o[0] + 7.62, o[1])
    q.at("C506", 1, o2[0] + 7.62, o2[1], {1: L, 2: R}); q.w(o2, ("C506", 1)); c = q.pin("C506", 2); q.at("R507", 1, c[0] + 12.7, o2[1], {1: L, 2: R}); q.w(c, ("R507", 1)); q.at("R508", 1, c[0] + 5.08, o2[1] + 5.08, {1: U, 2: DN}); q.w((c[0] + 5.08, o2[1]), ("R508", 1)); q.t("R508", 2); q.t("R507", 2, 5.08)
    # Versorgung des Verstaerkers
    xs, ys = X, Y + 96.52; q.at("FB501", 1, xs, ys, {1: L, 2: R}); q.t("FB501", 1); xe = xs + 71.12; q.w(("FB501", 2), (xe, ys)); s.power("mux:+5VA", xe, ys, rot=0)
    q.rflag(xs + 25.4, ys); q.p("TP506", xs + 43.18, ys - 5.08); q.w(("TP506", 1), (xs + 43.18, ys))
    for r, dx in (("C509", 17.78), ("C510", 33.02)): q.at(r, 1, xs + dx, ys + 5.08, {1: U, 2: DN}); q.w((xs + dx, ys), (r, 1)); q.t(r, 2)
    xd = xs + 53.34; q.at("R509", 1, xd, ys + 5.08, {1: U, 2: DN}); q.w((xd, ys), ("R509", 1)); m = q.pin("R509", 2); q.at("R510", 1, xd, m[1] + 7.62, {1: U, 2: DN}); q.w(m, ("R510", 1)); q.t("R510", 2); ym = m[1] + 2.54
    xq = xd + 48.26; q.w((xd, ym), (xq, ym)); s.label("PRE_VM", xq, ym)
    for r, dx in (("C507", 12.7), ("C508", 27.94)): q.at(r, 1, xd + dx, ym + 5.08, {1: U, 2: DN}); q.w((xd + dx, ym), (r, 1)); q.t(r, 2)
    q.p("TP502", xd + 40.64, ym - 5.08); q.w(("TP502", 1), (xd + 40.64, ym)); q.p("U501", xs + 137.16, ys + 10.16, unit=3); q.ts("U501", "4 8", unit=3)
    s.note("S2: Verstärkung 100 (40 dB) in zwei Stufen mit je 10. SPICE: Bandbreite 1,16 MHz, untere Grenze 43 Hz.\nIn Ruhe überbrückt K_PRE den Verstärker. C501 ist auf 100 V ausgelegt, D506 begrenzt den Eingang.\nABWEICHUNG A3: OPA2365 an 5 V statt Verstärker mit zwei Versorgungen, der Ausgang ist wechselspannungsgekoppelt.", X + 200.66, Y + 104.14, 1.27)
    s.block_end()
    # ------------------------------------------------ Multimeter
    s.block_start("MULTIMETER, 4-LEITER-MESSUNG UND STROMMESSUNG IM RUHESTROMPFAD (S3, S8)"); X, Y = 50.8, 300.99; X = round(X / 1.27) * 1.27
    q.at("J501", 1, X, Y, rot=0, mirror="y"); q.at("K504", 3, X + 50.8, Y, **KW); q.w(("J501", 1), ("K504", 3)); s.label("DMM_HI", X + 30.48, Y); j2, k6 = q.pin("J501", 2), q.pin("K504", 6)
    q.w(j2, (X + 25.4, j2[1]), (X + 25.4, k6[1]), k6); s.label("DMM_LO", X + 30.48, k6[1]); q.ts("J501", "3 4"); q.coil("K504"); q.t("K504", 2, 5.08); q.t("K504", 7, 5.08)
    k4 = q.pin("K504", 4); q.at("K505", 3, k4[0] + 45.72, k4[1], **KW); q.w(k4, ("K505", 3)); q.w(("K504", 5), ("K505", 6)); s.label("IQ_HI", k4[0] + 27.94, k4[1]); s.label("IQ_LO", k4[0] + 27.94, q.pin("K504", 5)[1]); q.coil("K505")
    for k in "2 4 5 7".split(): q.t("K505", k, 5.08)
    relay(q, "K506", X + 172.72, Y, skip="4 5"); k4, k5 = q.pin("K506", 4), q.pin("K506", 5); xv = k4[0] + 7.62; q.w(k4, (xv, k4[1]), (xv, k5[1])); q.at("F502", 1, xv + 5.08, k5[1], {1: L, 2: R}); q.w(k5, (xv, k5[1]), ("F502", 1)); q.t("F502", 2); s.label("LOGND", xv, k5[1] - 1.27, angle=90); q.at("J502", 1, X + 241.3, Y, rot=0); a, b = q.pin("J502", 1), q.pin("J502", 2); xj = a[0] - 5.08; q.w(a, (xj, a[1]), (xj, b[1]), b); q.w((xj, b[1]), (xj, b[1] + 5.08)); s.power("GND", xj, b[1] + 5.08)
    s.note("K_DMMSRC wählt zwischen Prüfspitzen (Ruhe) und Ruhestrom-Abgriff, K_IQSEL zwischen Pfad A und B.\nK_LOGND legt DMM-LO nur auf Befehl über F502 an GND: Ein Bedienfehler schließt den Prüfling nicht hart kurz. SENSE HI/LO kommen von Prüfspitze 3 und 4.\nJ502 verbindet die Masse des Prüflings mit GND des Multiplexers.", X, Y + 30.48, 1.27)
    s.block_end()
    # ------------------------------------------------ Strommessung
    s.block_start("STROMSIGNAL AUF OSZILLOSKOP (S7)"); X, Y = 381.0, 300.99
    relay(q, "K502", X, Y); relay(q, "K503", X + 66.04, Y); s.note("In Ruhe führen CH3 und CH4 die Prüfspitzen 3 und 4.\nMit K_ISCA zeigt CH4 den Strom von Pfad A, mit K_ISCB zeigt CH3 den Strom von Pfad B.", X - 15.24, Y + 25.4, 1.27); s.block_end()
    # ------------------------------------------------ Generator
    s.block_start("GENERATOR-EINGANG MIT FEHLERSPANNUNGSSCHUTZ", pad=20.32); X, Y = 50.8, 381.0
    q.po("J503", X, Y, {1: R, 2: DN}); q.t("J503", 2); g = q.pin("J503", 1); xa = X + 45.72; q.w(g, (xa, Y)); s.label("GEN_IN", X + 30.48, Y); xf = X + 20.32
    q.at("F501", 2, xf + 5.08, Y - 27.94, {2: L, 1: R}); q.w((xf, Y), (xf, Y - 27.94), ("F501", 2)); q.t("F501", 1, 5.08); yc, yn = Y - 15.24, Y + 15.24; xb, xc = xa + 25.4, xa + 50.8
    for u, lo, x in (("D501", "D502", xa), ("D503", "D504", xc)):
        q.at(u, 2, x, Y - 2.54, {2: DN, 1: U}); q.at(lo, 1, x, Y + 2.54, {1: U, 2: DN}); q.w((u, 2), (lo, 1)); q.w((u, 1), (x, yc)); q.w((lo, 2), (x, yn))
    q.at("D505", 1, xb, Y - 3.81, {1: U, 2: DN}); q.w(("D505", 1), (xb, yc)); q.w(("D505", 2), (xb, yn)); q.w((xa, yc), (xb, yc), (xc, yc)); q.w((xa, yn), (xb, yn), (xc, yn)); q.w((xc, Y), (xc + 7.62, Y)); s.power("GND", xc + 7.62, Y, rot=s._power_rot("GND", (1, 0)))
    s.label("GEN_CP", xa + 5.08, yc); s.label("GEN_CN", xa + 5.08, yn)
    s.note("Fehlt der Verriegelung ein Relais, kann bis 30 V an den Generator gelangen.\nDie Dioden-Brücke mit D505 begrenzt auf etwa 16,6 V, F501 trennt danach.\nKapazität in Ruhe etwa 15 pF, damit bleibt die Signalform bis 20 MHz erhalten.", X, Y + 27.94, 1.27); s.block_end()
    # ------------------------------------------------ Testspannung
    s.block_start("TESTSPANNUNG FÜR DURCHGANGSTEST (D1, D4)"); X, Y = 241.3, 381.0; X = round(X / 1.27) * 1.27
    q.at("R515", 1, X, Y, {1: L, 2: R}); q.t("R515", 1); xr = X + 53.34; q.w(("R515", 2), (xr, Y)); s.power("mux:+3V3A", xr, Y)
    q.rflag(X + 25.4, Y)
    for r, dx in (("C514", 17.78), ("C515", 33.02)): q.at(r, 1, X + dx, Y + 5.08, {1: U, 2: DN}); q.w((X + dx, Y), (r, 1)); q.t(r, 2)
    q.p("TP504", X + 45.72, Y - 5.08); q.w(("TP504", 1), (X + 45.72, Y)); q.at("R511", 1, xr, Y + 5.08, {1: U, 2: DN}); q.w((xr, Y), ("R511", 1)); m = q.pin("R511", 2); ym = m[1] + 2.54; q.at("R512", 1, xr, ym + 5.08, {1: U, 2: DN}); q.w(m, ("R512", 1)); q.t("R512", 2)
    xu = xr + 30.48; q.at("U502", 3, xu, ym, unit=1); q.w((xr, ym), ("U502", 3)); s.label("VT_REF", xr + 5.08, ym); q.at("C511", 1, xr + 20.32, ym + 5.08, {1: U, 2: DN}); q.w((xr + 20.32, ym), ("C511", 1)); q.t("C511", 2)
    n, o = q.pin("U502", 2, 1), q.pin("U502", 1, 1); q.w(n, (n[0] - 2.54, n[1]), (n[0] - 2.54, n[1] + 7.62), (o[0] + 2.54, n[1] + 7.62), (o[0] + 2.54, o[1]), o)
    q.at("U503", 3, o[0] + 25.4, o[1], unit=1, rot=0, mirror="y"); q.w((o[0] + 2.54, o[1]), ("U503", 3)); s.label("VT_BUF", o[0] + 10.16, o[1]); p1 = q.pin("U503", 1, 1); q.at("R513", 2, p1[0] - 5.08, p1[1], {2: R, 1: L}); q.w(("R513", 2), p1); q.t("R513", 1)
    a = q.pin("U503", 4, 1); q.w(a, (a[0] + 20.32, a[1])); q.end("VTEST", a[0] + 20.32, a[1]); q.p("TP501", a[0] + 10.16, a[1] - 5.08); q.w(("TP501", 1), (a[0] + 10.16, a[1]))
    c = q.pin("U503", 6, 1); q.at("R514", 1, c[0] + 7.62, c[1] + 5.08, {1: U, 2: DN}); q.w(c, (c[0] + 7.62, c[1]), ("R514", 1)); q.w((c[0] + 7.62, c[1]), (c[0] + 20.32, c[1])); q.end("VTEST_SEL", c[0] + 20.32, c[1]); q.t("R514", 2)
    yb = Y + 60.96; q.at("U502", 5, X + 17.78, yb, unit=2, mirror="x" if q.s.lib.get(spec.PARTS["U502"][0]).find_pin("5", 2)["y"] < 0 else None); q.t("U502", 5, 5.08, unit=2); n, o = q.pin("U502", 6, 2), q.pin("U502", 7, 2); q.w(n, (n[0] - 2.54, n[1]), (n[0] - 2.54, n[1] + 7.62), (o[0] + 2.54, n[1] + 7.62), (o[0] + 2.54, o[1]), o)
    for u, dx in (("U502", 63.5), ("U503", 101.6)):
        un = 3 if u == "U502" else 2; q.p(u, X + dx, yb, unit=un); q.ts(u, "4 8" if un == 3 else "2 5", unit=un); cc = "C513" if u == "U502" else "C512"; q.p(cc, X + dx + 15.24, yb); q.ts(cc, "1 2")
    q.p("TP505", X + 139.7, yb - 5.08); q.t("TP505", 1)
    s.note("D4: 3,3 V x 1/13 = 254 mV, bei 25 °C leitet keine Halbleiterstrecke. VTEST_SEL = 0 (Ruhe): 254 mV. VTEST_SEL = 1: 3,3 V über 1 kOhm, nur auf ausdrücklichen Befehl (D6).\nDie zweite Hälfte von U502 ist als Spannungsfolger beschaltet und wird nicht benutzt.", X, yb + 25.4, 1.27); s.block_end(); s.arrange(); return s
