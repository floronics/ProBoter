"""Bestueckungszeichnung und Druckansichten (F-32): zeichnung.py <board> <zielordner>   (KiCad-Python)
Zeichnet auf einer Kopie: F.Fab nur mit Umriss, Polzeichen und Referenz, ohne Pads und ohne Wert. Jede Referenz steht im oder am eigenen Umriss und ueberdeckt keine andere. A3, groesster passender Massstab (etwa 1,6:1) mit Massstabsbalken, schwarz auf weiss. Nicht bestueckte Teile tragen einen Stern. Bricht ab, wenn ein bestuecktes Teil keine freie Referenz hat."""
import math, os, subprocess, sys, tempfile, pcbnew
CLI = r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"; F, T = pcbnew.FromMM, pcbnew.ToMM
def q4(b): return (T(b.GetLeft()), T(b.GetTop()), T(b.GetRight()), T(b.GetBottom()))
def strecke(a, x0, y0, x1, y1, m=.06):   # Strecke schneidet Rechteck a
    t0, t1 = 0, 1; dx, dy = x1 - x0, y1 - y0
    for p, q in ((-dx, x0 - a[0] + m), (dx, a[2] + m - x0), (-dy, y0 - a[1] + m), (dy, a[3] + m - y0)):
        if abs(p) < 1e-9:
            if q < 0: return False
        elif p < 0: t0 = max(t0, q / p)
        else: t1 = min(t1, q / p)
        if t0 > t1: return False
    return True
def kreuzt(g, a):   # beruehrt die Linie der Form das Textfeld a?
    s = g.GetShape(); P = None
    if s == pcbnew.SHAPE_T_SEGMENT: return strecke(a, T(g.GetStart().x), T(g.GetStart().y), T(g.GetEnd().x), T(g.GetEnd().y))
    if s == pcbnew.SHAPE_T_POLY: o = g.GetPolyShape().Outline(0); P = [(T(o.CPoint(i).x), T(o.CPoint(i).y)) for i in range(o.PointCount())]
    elif s == pcbnew.SHAPE_T_RECT: k = q4(g.GetBoundingBox()); P = [(k[0], k[1]), (k[2], k[1]), (k[2], k[3]), (k[0], k[3])]
    if P: return any(strecke(a, *P[i - 1], *P[i]) for i in range(len(P)))
    if s == pcbnew.SHAPE_T_CIRCLE:
        c = (T(g.GetCenter().x), T(g.GetCenter().y)); R_ = T(g.GetRadius()); fern = max(math.hypot(x - c[0], y - c[1]) for x in (a[0], a[2]) for y in (a[1], a[3])); nah = math.hypot(max(a[0] - c[0], c[0] - a[2], 0), max(a[1] - c[1], c[1] - a[3], 0)); return nah < R_ + .06 and fern > R_ - .06
    k = q4(g.GetBoundingBox()); return k[0] < a[2] and a[0] < k[2] and k[1] < a[3] and a[1] < k[3]
def main(quelle, Z, name="mux-v2"):
    b = pcbnew.LoadBoard(quelle); FAB = pcbnew.F_Fab; R = {}; fest = []; linien = []
    for f in b.GetFootprints():
        r = f.GetReference()
        for g in list(f.GraphicalItems()):
            if g.GetLayer() == FAB and g.GetClass() in ("PCB_TEXT", "PCB_TEXTBOX"): f.Delete(g)
            elif g.GetLayer() == FAB and g.GetClass() == "PCB_SHAPE": g.SetWidth(F(.08)); linien.append((r, g))
        f.Value().SetVisible(False)
        if f.GetLayer() != pcbnew.F_Cu or r.startswith(("TP", "FID")): continue
        S = [g for q, g in linien if q == r]
        if S: k = [q4(g.GetBoundingBox()) for g in S]
        else: k = [q4(p.GetBoundingBox()) for p in f.Pads()]
        kante = b.GetBoardEdgesBoundingBox(); E4 = q4(kante)
        R[r] = (f, (min(a[0] for a in k), min(a[1] for a in k), max(a[2] for a in k), max(a[3] for a in k)))
    TX = []; frei = lambda a: all(a[0] > o[2] + .05 or o[0] > a[2] + .05 or a[1] > o[3] + .05 or o[1] > a[3] + .05 for o in TX)
    def text(r, x, y, h, w, v=.9):
        t = pcbnew.PCB_TEXT(b); t.SetText(r); t.SetLayer(FAB); t.SetTextSize(pcbnew.VECTOR2I(F(h * v), F(h))); t.SetTextThickness(F(h * .13)); t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_CENTER); t.SetVertJustify(pcbnew.GR_TEXT_V_ALIGN_CENTER); t.SetTextAngleDegrees(w); t.SetPosition(pcbnew.VECTOR2I(F(x), F(y))); return t
    schlecht = []; klein = 9; beruehrt = []; winzig = []
    for r, (f, voll) in sorted(R.items(), key=lambda z: (z[1][1][2] - z[1][1][0]) * (z[1][1][3] - z[1][1][1])):
        k = (max(voll[0], E4[0] + .3), max(voll[1], E4[1] + .3), min(voll[2], E4[2] - .3), min(voll[3], E4[3] - .3))   # Text nur auf der Platine, nicht auf der Kante
        name_ = r + ("" if f.GetFieldsText().get("LCSC") and not f.IsDNP() else "*"); B, H = k[2] - k[0], k[3] - k[1]; w = 90 if H > B * 1.2 else 0; L, W = max(B, H), min(B, H); best = None; rahmen = bool([1 for q, g in linien if q == r])
        eigene = [g for q, g in linien if q == r]
        def umriss(g):   # Kante oder ganze Form des Umrisses
            g4 = q4(g.GetBoundingBox())
            if all(abs(g4[i] - voll[i]) < .3 for i in range(4)): return True
            return g.GetShape() == pcbnew.SHAPE_T_SEGMENT and any(abs(g4[i] - voll[i]) < .12 and abs(g4[(i + 2) % 4] - voll[i]) < .12 for i in range(4))
        for h in (1.2, 1.0, .8) if rahmen else ():   # zuerst eine Stelle, an der keine eigene Linie im Weg ist
            for v in sorted((i * .05 for i in range(-6, 7)), key=abs):
                for u_ in sorted((i * .1 for i in range(-3, 4)), key=abs):
                    x = text(name_, (k[0] + k[2]) / 2 + (u_ * B if w else v * B), (k[1] + k[3]) / 2 + (v * H if w else u_ * H), h, w); a = q4(x.GetEffectiveTextShape().BBox())
                    if a[0] > k[0] + .12 and a[1] > k[1] + .12 and a[2] < k[2] - .12 and a[3] < k[3] - .12 and frei(a) and not any(kreuzt(g, a) for g in eigene): best = (x, a, h); break
                if best: break
            if best: break
        fremd = [g for q, g in linien if q != r]
        for rand in () if best else ((.24, .12, 0) if rahmen else (-9,)):   # Abstand zum Rahmen in Leserichtung, 0 nur im Notfall
            for h, v in ((1.2, .9), (1.0, .9), (.8, .9), (.7, .9), (.6, .9), (.6, .75), (.5, .9), (.5, .75), (.45, .75), (.45, .65), (.45, .55), (.45, .46), (.45, .4)):   # so gross wie moeglich
                x = text(name_, (k[0] + k[2]) / 2, (k[1] + k[3]) / 2, h, w, v); a = q4(x.GetEffectiveTextShape().BBox()); la, wa = (a[3] - a[1], a[2] - a[0]) if w else (a[2] - a[0], a[3] - a[1])
                if la <= L - rand and wa <= W - min(rand, .12) and frei(a) and (rand < .12 or not any(umriss(g) and kreuzt(g, a) for g in eigene)) and (rahmen or not any(kreuzt(g, a) for g in fremd)): best = (x, a, h, v); break
            if best: break
        if best and rahmen and best[2] < .5 and len(best) > 3 and best[3] < .5: winzig.append(r)   # Rahmen wie SOD-882: nur gestaucht lesbar (F-50), die Legende nennt die Reihenfolge
        if best and rahmen and best[2] < .8 and rand < .12: beruehrt.append(r)
        if not best: schlecht.append(r); continue
        b.Add(best[0]); TX.append(best[1]); klein = min(klein, best[2])
        for q, g in linien:   # Diodensymbole und andere innere Linien im Textfeld entfernen, der Umriss bleibt
            if q != r or umriss(g) or not kreuzt(g, best[1]): continue   # der Umriss bleibt immer stehen
            g.SetLayer(pcbnew.Dwgs_User)
        p1 = f.FindPadByNumber("1") or f.FindPadByNumber("A") or f.FindPadByNumber("K")
        P_ = [q4(p.GetBoundingBox()) for p in f.Pads()]; mitte = p1 and math.hypot(T(p1.GetPosition().x) - (min(a[0] for a in P_) + max(a[2] for a in P_)) / 2, T(p1.GetPosition().y) - (min(a[1] for a in P_) + max(a[3] for a in P_)) / 2) < .2   # Pin 1 in der Mitte sagt nichts ueber die Lage
        if p1 and not mitte and f.GetFieldsText().get("LCSC") and f.GetFieldsText().get("LCSC") != "C45961" and not str(f.GetFPID().GetLibItemName()).startswith(("R_", "C_0", "C_1", "L_", "Fuse", "Ferrite")):   # Punkt an Pin 1, nur bei Teilen mit Richtung. C45961 ist zweiseitig
            c = p1.GetPosition(); cx, cy = T(c.x), T(c.y); s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_CIRCLE); s.SetLayer(FAB); s.SetFilled(True); d = .16; x, y = min(max(cx, k[0] - .3), k[2] + .3), min(max(cy, k[1] - .3), k[3] + .3)
            for _ in range(12):
                if all(x + d < o[0] or o[2] < x - d or y + d < o[1] or o[3] < y - d for o in TX): break
                m = ((k[0] + k[2]) / 2, (k[1] + k[3]) / 2); n = math.hypot(cx - m[0], cy - m[1]) or 1; x += (cx - m[0]) / n * .15; y += (cy - m[1]) / n * .15
            s.SetCenter(pcbnew.VECTOR2I(F(x), F(y))); s.SetEnd(pcbnew.VECTOR2I(F(x + d), F(y))); s.SetWidth(0); b.Add(s)
    print(f"Bestueckungszeichnung: {len(TX)} Referenzen, kleinste Schrift {klein} mm, Text am Rahmen {beruehrt}, in der Legende {winzig}, ohne Platz {schlecht}")
    if schlecht: raise SystemExit("Teile ohne lesbare Referenz: " + ", ".join(schlecht))
    for l in (FAB, pcbnew.F_SilkS, pcbnew.B_SilkS):   # Legende und Massstabsbalken unter der Platine
        tb = b.GetTitleBlock(); s = f"{tb.GetTitle()}  Rev. {tb.GetRevision()}  " + ("Bestueckung oben.  Punkt = Pin 1 (Diode, LED: Kathode, Elko: Plus).  * = nicht bestueckt" if l == FAB else "Druck oben" if l == pcbnew.F_SilkS else "Druck unten, Ansicht von unten") + "      50 mm:"
        x = pcbnew.PCB_TEXT(b); x.SetText(s); x.SetLayer(l); x.SetTextSize(pcbnew.VECTOR2I(F(1.5), F(1.5))); x.SetTextThickness(F(.2)); x.SetMirrored(l == pcbnew.B_SilkS); x.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT); u = l == pcbnew.B_SilkS; x.SetPosition(pcbnew.VECTOR2I(F(E4[2] - 1 if u else E4[0] + 1), F(E4[3] + 3.5))); b.Add(x); g4 = q4(x.GetEffectiveTextShape().BBox()); x0 = g4[0] - 2 if u else g4[2] + 2
        if l == FAB and winzig:
            assert {R[r][0].GetFieldsText().get("LCSC") for r in winzig} == {"C45961"}, winzig   # Ortsangabe gilt nur fuer die Schutzdioden an der LAN-Buchse
            y = pcbnew.PCB_TEXT(x); y.SetText("Vier kleine Dioden links neben J1201, von oben nach unten: " + ", ".join(sorted(winzig, key=lambda r: R[r][1][1])) + " (gleich, ohne Polung)"); y.SetPosition(pcbnew.VECTOR2I(F(E4[0] + 1), F(E4[3] + 6.5))); b.Add(y)
        for a_, e_ in (((x0, 3.5), (x0 + (-50 if u else 50), 3.5)), ((x0, 2.7), (x0, 4.3)), ((x0 + (-50 if u else 50), 2.7), (x0 + (-50 if u else 50), 4.3))):
            g = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT); g.SetLayer(l); g.SetStart(pcbnew.VECTOR2I(F(a_[0]), F(E4[3] + a_[1]))); g.SetEnd(pcbnew.VECTOR2I(F(e_[0]), F(E4[3] + e_[1]))); g.SetWidth(F(.2)); b.Add(g)
    def flaeche(t):   # Text als gefuellte Flaeche: Betrachter wie poppler verschlucken sonst duenne Striche der Schrift, aus U602 wird J602
        s = pcbnew.SHAPE_POLY_SET(); t.TransformTextToPolySet(s, 0, F(.005), pcbnew.ERROR_INSIDE); s.Simplify(); assert s.OutlineCount() > 0
        for i in range(s.OutlineCount()):   # eine Form zeichnet nur einen Umriss
            e = pcbnew.SHAPE_POLY_SET(); e.AddOutline(s.Outline(i)); [e.AddHole(s.Hole(i, j)) for j in range(s.HoleCount(i))]
            g = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_POLY); g.SetPolyShape(e); g.SetLayer(t.GetLayer()); g.SetFilled(True); g.SetWidth(0); b.Add(g)
    druck = (pcbnew.F_SilkS, pcbnew.B_SilkS); n = 0
    for t in [t for t in b.GetDrawings() if t.GetClass() == "PCB_TEXT" and t.GetLayer() in (FAB, *druck)]: flaeche(t); b.Delete(t); n += 1
    for f in b.GetFootprints():
        q = f.Reference()
        if q.IsVisible() and q.GetLayer() in druck: flaeche(q); q.SetVisible(False); n += 1
        for t in [t for t in f.GraphicalItems() if t.GetClass() == "PCB_TEXT" and t.GetLayer() in druck and t.IsVisible()]: flaeche(t); f.Delete(t); n += 1
    print(n, "Texte als Flaechen ausgegeben")
    with tempfile.TemporaryDirectory() as d:
        k = os.path.join(d, "z.kicad_pcb"); pcbnew.SaveBoard(k, b); s = open(k, encoding="utf-8").read(); assert s.count('(paper "A4")') == 1; open(k, "w", encoding="utf-8").write(s.replace('(paper "A4")', '(paper "A3")'))
        for l, n in (("F.Fab,Edge.Cuts", "bestueckungszeichnung"), ("F.SilkS,Edge.Cuts", "bestueckungsdruck_oben"), ("B.SilkS,Edge.Cuts", "bestueckungsdruck_unten")):
            r = subprocess.run([CLI, "pcb", "export", "pdf", "-l", l, "--mode-single", "--black-and-white", "--scale", "0", "--drill-shape-opt", "0", *(["--mirror"] if l[0] == "B" else []), "-o", os.path.join(Z, f"{name}_{n}.pdf"), k], capture_output=True, text=True)
            if r.returncode: raise SystemExit(r.stderr[-500:])
if __name__ == "__main__": os.makedirs(sys.argv[2], exist_ok=True); main(sys.argv[1], sys.argv[2])
