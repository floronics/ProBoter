"""Bestueckungsdruck nach Review Runde 1 (F-06, F-09, F-10, F-11, F-24): silk_neu.py <board> <ziel>   (KiCad-Python)
silk_neu.py <board> <ziel> teil: nur die Texte im Lastbereich und Referenzen, die nicht mehr frei stehen; alles andere bleibt (nach einem Umbau).
Funktionstexte 1,0 mm hoch mit 0,15 mm Strich, Referenzen 0,8 mm mit 0,15 mm Strich. Referenzen, die Pads, Texte oder Linien beruehren, wandern an die naechste freie Stelle."""
import sys, math, pcbnew
TEIL = "teil" in sys.argv[3:]
B = pcbnew.LoadBoard(sys.argv[1]); F, T = pcbnew.FromMM, pcbnew.ToMM; P = lambda x, y: pcbnew.VECTOR2I(F(x + 40), F(y + 30)); SK = pcbnew.F_SilkS
fp = {f.GetReference(): f for f in B.GetFootprints()}; q4 = lambda b: (T(b.GetLeft()) - 40, T(b.GetTop()) - 30, T(b.GetRight()) - 40, T(b.GetBottom()) - 30)
def bb(t): return q4(t.GetEffectiveTextShape().BBox())
def hof(r): f = fp[r]; f.BuildCourtyardCaches(); return q4(f.GetCourtyard(pcbnew.F_CrtYd).BBox())
HOF = {r: hof(r) for r in fp if not r.startswith(("TP", "FID"))}
def teile(r):   # Hof als waagrechte Streifen, damit neben einem L-foermigen Koerper (K801) Platz bleibt
    f = fp[r]; f.BuildCourtyardCaches(); c = f.GetCourtyard(pcbnew.F_CrtYd).Outline(0); p = [(T(c.CPoint(i).x) - 40, T(c.CPoint(i).y) - 30) for i in range(c.PointCount())]; ys = sorted({round(y, 3) for _, y in p}); out = []
    for a, b in zip(ys, ys[1:]):
        if b - a < .05: continue
        m = (a + b) / 2; xs = [x1 + (x2 - x1) * (m - y1) / (y2 - y1) for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]) if (y1 > m) != (y2 > m)]; out.append((min(xs), a, max(xs), b))
    return out
if "K801" in HOF:
    for i, s in enumerate(teile("K801")): HOF["K801" + "_" * i] = s
PAD = [q4(p.GetBoundingBox()) for f in fp.values() for p in f.Pads() if p.IsOnLayer(pcbnew.F_Cu) or p.GetDrillSizeX()]
for f in fp.values():
    for p in f.Pads():   # NPTH ohne Kupfer
        if p.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH: PAD.append(q4(p.GetBoundingBox()))
LIN = []   # Linien der Bauteilumrisse als (x0, y0, x1, y1, halbe Breite)
for g in [g for f in fp.values() for g in f.GraphicalItems()] + list(B.GetDrawings()):
    if g.GetLayer() != SK or g.GetClass() != "PCB_SHAPE": continue
    w = T(g.GetWidth()) / 2
    if g.GetShape() == pcbnew.SHAPE_T_SEGMENT: a, b = g.GetStart(), g.GetEnd(); LIN.append((T(a.x) - 40, T(a.y) - 30, T(b.x) - 40, T(b.y) - 30, w))
    else: x0, y0, x1, y1 = q4(g.GetBoundingBox()); LIN += [(x0, y0, x1, y0, 0), (x0, y1, x1, y1, 0), (x0, y0, x0, y1, 0), (x1, y0, x1, y1, 0), (x0, y0, x1, y1, 0)]
FEST = [(185.4, 111.4, 194.6, 122.8)]   # Seriennummernfeld
def schnitt(a, b, m): return a[0] - m < b[2] and b[0] < a[2] + m and a[1] - m < b[3] and b[1] < a[3] + m
def linie(a, l, m):   # Rechteck gegen Strecke (Liang-Barsky)
    x0, y0, x1, y1, w = l; m += w; t0, t1 = 0, 1; dx, dy = x1 - x0, y1 - y0
    for p, q in ((-dx, x0 - a[0] + m), (dx, a[2] + m - x0), (-dy, y0 - a[1] + m), (dy, a[3] + m - y0)):
        if abs(p) < 1e-9:
            if q < 0: return False
        else:
            r = q / p
            if p < 0: t0 = max(t0, r)
            else: t1 = min(t1, r)
            if t0 > t1: return False
    return True
TXT = lambda: [t for t in B.GetDrawings() if t.GetClass() == "PCB_TEXT" and t.GetLayer() == SK] + [g for f in fp.values() for g in f.GraphicalItems() if g.GetClass() == "PCB_TEXT" and g.GetLayer() == SK] + [f.Reference() for f in fp.values() if f.Reference().IsVisible() and f.Reference().GetLayer() == SK]
KEY = lambda t: t.m_Uuid.AsString(); BOX = {}
NAH = None   # nur Hindernisse im Suchfenster: gleiche Ergebnisse, aber viel schneller
def fenster(x, y, r):
    global NAH; w = (x - r, y - r, x + r, y + r); NAH = ([p for p in PAD if schnitt(w, p, 1)], [l for l in LIN if schnitt(w, (min(l[0], l[2]), min(l[1], l[3]), max(l[0], l[2]), max(l[1], l[3])), 1 + l[4])], {q for q, h in HOF.items() if schnitt(w, h, 1)}, {k: b for k, b in BOX.items() if schnitt(w, b, 1)})
def frei(g, ich, m=.12, hoefe=()):
    if NAH: PAD_, LIN_, HOF_, BOX_ = NAH; return g[0] > .4 and g[1] > .4 and g[2] < 199.6 and g[3] < 139.6 and not any(schnitt(g, p, m) for p in PAD_) and not any(schnitt(g, f, m) for f in FEST) and not any(linie(g, l, .1) for l in LIN_) and not any(k != ich and schnitt(g, b, m) for k, b in BOX_.items()) and not any(r in HOF_ and schnitt(g, HOF[r], 0) for r in hoefe)
    return g[0] > .4 and g[1] > .4 and g[2] < 199.6 and g[3] < 139.6 and not any(schnitt(g, p, m) for p in PAD) and not any(schnitt(g, f, m) for f in FEST) and not any(linie(g, l, .1) for l in LIN) and not any(k != ich and schnitt(g, b, m) for k, b in BOX.items()) and not any(schnitt(g, HOF[r], 0) for r in hoefe)
def stil(t, h, s, fett=False, breit=1): t.SetTextSize(pcbnew.VECTOR2I(F(h * breit), F(h))); t.SetBold(fett); t.SetTextThickness(F(s))
def neu(s, h=1.0, st=.15, rot=0, links=False, breit=1):
    t = pcbnew.PCB_TEXT(B); t.SetText(s); t.SetLayer(SK); stil(t, h, st, breit=breit); t.SetTextAngleDegrees(rot); t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT if links else pcbnew.GR_TEXT_H_ALIGN_CENTER); B.Add(t); return t
def setze(t, x, y):   # Mitte der Textbox auf x, y
    g = bb(t); p = t.GetPosition(); t.SetPosition(pcbnew.VECTOR2I(p.x + F(x - (g[0] + g[2]) / 2), p.y + F(y - (g[1] + g[3]) / 2))); BOX[KEY(t)] = bb(t)
def suche(t, x, y, reich, rots=(0,), meide=(), schritt=.2, was="", ok=None):   # naechste freie Stelle um x, y
    global NAH; best = None; g = bb(t); fenster(x, y, reich + max(g[2] - g[0], g[3] - g[1]) + 1)
    for rot in rots:
        t.SetTextAngleDegrees(rot); g = bb(t); w, h = (g[2] - g[0]) / 2, (g[3] - g[1]) / 2; n = int(reich / schritt)
        for i in range(-n, n + 1):
            for k in range(-n, n + 1):
                d = math.hypot(i, k) * schritt + (.6 if rot else 0)
                if d > reich or best and d >= best[0]: continue
                a, b = x + i * schritt, y + k * schritt
                if frei((a - w, b - h, a + w, b + h), KEY(t), hoefe=meide) and (ok is None or ok((a - w, b - h, a + w, b + h))): best = (d, a, b, rot)
    NAH = None
    if not best: return False
    t.SetTextAngleDegrees(best[3]); setze(t, best[1], best[2]); return True
# ---- 1. Strichstaerken und Hoehen
for t in TXT():
    h, s = T(t.GetTextHeight()), T(t.GetTextThickness())
    if s < .1499: t.SetTextThickness(F(.15))
for f in fp.values():
    if f.Reference().GetLayer() == SK: stil(f.Reference(), .8, .15)   # Referenzen auf der Unterseite (Testpunkte) bleiben 1,0 mm hoch
R = {r: f.Reference() for r, f in fp.items() if f.Reference().IsVisible() and f.Reference().GetLayer() == SK}
# ---- 2. Alte Texte weg, die neu gesetzt werden
WEG = ("HEAD ", "DUT OUT", "LAST\n", "JP6", "JP7", "10R EIN", "EIN A", "EIN B", "HI", "LO", "SHI", "SLO", "DMM 30 V", "RESET", "LAN", "Alle Signale max. 30 V SELV")
for t in [t for t in B.GetDrawings() if t.GetClass() == "PCB_TEXT" and t.GetLayer() == SK]:
    s = t.GetText()
    if s.startswith(("DUT OUT", "LAST\n")) or not TEIL and (s.startswith(("HEAD ", "JP6", "JP7")) or s in WEG): B.Delete(t)
NETZN = ("GND", "PGND", "GND24", "+5V", "+3V3", "+3V3A", "+5VA", "+3V3_LAN", "LAN_1V2", "VCOIL", "+24V_F", "PA_12V", "PB_12V")
for t in [t for t in B.GetDrawings() if t.GetClass() == "PCB_TEXT" and t.GetLayer() == pcbnew.B_SilkS and t.GetText() in NETZN and not TEIL]: B.Delete(t)   # Abschnitt 4 setzt sie neu, sonst staenden sie doppelt
for t in B.GetDrawings():   # Texte neben den verschobenen Teilen im Lastbereich
    if t.GetClass() == "PCB_TEXT" and t.GetLayer() == SK and t.GetText() in ("PGND-GND", "LAST"): t.SetTextAngleDegrees(0); g = q4(t.GetEffectiveTextShape().BBox()); x, y = {"PGND-GND": (98.6, 81.6), "LAST": (98.55, 95.7)}[t.GetText()]; p = t.GetPosition(); t.SetPosition(pcbnew.VECTOR2I(p.x + F(x - (g[0] + g[2]) / 2), p.y + F(y - (g[1] + g[3]) / 2)))
if TEIL: t = fp["D801"].Reference(); t.SetTextAngleDegrees(0); g = q4(t.GetEffectiveTextShape().BBox()); p = t.GetPosition(); t.SetPosition(pcbnew.VECTOR2I(p.x + F(115.5 - (g[0] + g[2]) / 2), p.y + F(121.0 - (g[1] + g[3]) / 2)))   # lag unter dem Bauteil
for r in ("JP601", "JP602", "JP701", "JP702"): fp[r].Reference().SetVisible(False); R.pop(r, None)   # Name steht im Funktionstext
for t in TXT(): BOX[KEY(t)] = bb(t)
LOS = {k: BOX.pop(KEY(t)) for k, t in R.items()}   # Referenzen weichen den Funktionstexten
fehlt = []
def funktion(s, x, y, reich, rots=(0,), meide=None, **k):
    t = neu(s, **k); alle = [r for r in HOF] if meide is None else meide
    if not suche(t, x, y, reich, rots, alle): fehlt.append(s); B.Delete(t)
    else: g = BOX[KEY(t)]; print(f"{s!r:44} bei {(g[0]+g[2])/2:6.2f} {(g[1]+g[3])/2:6.2f}  Abstand zum Wunsch {math.hypot((g[0]+g[2])/2-x, (g[1]+g[3])/2-y):.1f}")
def block(zeilen, x, y, reich, schritt, meide=None, breit=.88):   # mehrere Zeilen als einzelne Texte, linksbuendig, x/y = Mitte des Blocks
    T_ = [neu(s.strip(), links=True, breit=breit) for s in zeilen]; B_ = [bb(t) for t in T_]; E_ = [1.75 if s[0] == ' ' else 0 for s in zeilen]; w = max(b[2] - b[0] + e for b, e in zip(B_, E_)); hh = (len(zeilen) - 1) * schritt + 1.15; best = None; n = int(reich / .1); global NAH; fenster(x, y, reich + max(w, hh) + 1)
    for i in range(-n, n + 1):
        for k in range(-n, n + 1):
            d = math.hypot(i, k) * .1
            if d > reich or best and d >= best[0]: continue
            a, b = x + i * .1 - w / 2, y + k * .1 - hh / 2
            if all(frei((a + E_[j], b + j * schritt, a + E_[j] + q[2] - q[0], b + j * schritt + 1.15), None, hoefe=HOF if meide is None else meide) for j, q in enumerate(B_)): best = (d, a, b)
    NAH = None
    if not best: fehlt.append(zeilen[0]); [B.Delete(t) for t in T_]; return
    for j, (t, q) in enumerate(zip(T_, B_)): setze(t, best[1] + E_[j] + (q[2] - q[0]) / 2, best[2] + j * schritt + .575)
    print(f"{zeilen[0]!r} mit {len(zeilen)} Zeilen, Abstand zum Wunsch {best[0]:.1f}")
pad = lambda r, n: next((T(p.GetPosition().x) - 40, T(p.GetPosition().y) - 30) for p in fp[r].Pads() if p.GetNumber() == n)
funktion("DUT OUT\n30 V 8 A", 97.1, 117.4, 1.5, (90,)); funktion("LAST\n30 V 8 A", 118.3, 118.0, 2.5)
if not TEIL:
    for i in "1234":
        h, k = HOF[f"J{i}03"], HOF[f"K{i}01"]; pins = ["1 5V", "2 SW", "3 RSV", "  3V3", "4 GND"]
        if i == "4": block(pins, k[2] + 2.5, h[3] + 3.3, 1.5, 1.29); funktion("HEAD 4", h[2] - 3.5, h[3] + .8, 3.5, breit=.88)   # unter HEAD 4 sind nur 6,7 mm frei
        else: block([f"HEAD {i}"] + pins, *((h[2] - 1.2, h[3] + 4.7) if i == "3" else (k[2] + 2.9, h[3] + 4.7)), 3.0, 1.4)
    h = HOF["J501"]
    for n, s in enumerate(("HI", "LO", "SHI", "SLO"), 1): funktion(s, h[2] + .95, pad("J501", str(n))[1], 2.0, (90,))
    funktion("DMM\n30 V", h[2] + 4.2, 19.0, 4.0)
    for c, d in (("A", 0), ("B", 47)):
        n = "6" if c == "A" else "7"
        funktion(f"EIN {c}", 24.25 + d, 93.15, 3); funktion("10R EIN", 42 + d, 61.95, 3)
        g = HOF[f"JP{n}02"]; funktion(f"JP{n}02", (g[0] + g[2]) / 2, (g[1] + g[3]) / 2, 5)
        funktion(f"SCHALTER {c}: offen = langsam\nJP{n}01 (oben) schnell\nJP{n}02 (unten) sehr schnell", 30 + d, 56, 16, links=True)
    funktion("Alle Signale\nmax. 30 V SELV", 82.0, 13.0, 8, st=.2); funktion("RESET", 152.5, 80.6, 9); funktion("LAN", 189.8, 104.0, 4)
# ---- 3. Referenzen: behalten, wenn frei, sonst suchen
bleibt = [r for r in LOS if frei(LOS[r], None)]
for r in bleibt:
    if frei(LOS[r], None): BOX[KEY(R[r])] = LOS[r]
def abst(a, b): return math.hypot(max(b[0] - a[2], a[0] - b[2], 0), max(b[1] - a[3], a[1] - b[3], 0))
def eigen(r, g):   # Abstand zum eigenen Teil kleiner als zum naechsten fremden Teil, oder praktisch anliegend
    e = abst(g, HOF[r]) if r in HOF else 0; return e <= .35 or e < min(abst(g, HOF[x]) for x in HOF if x != r)
FT = {KEY(t): BOX[KEY(t)] for t in TXT() if KEY(t) in BOX and KEY(t) not in {KEY(x) for x in R.values()}}
def fern(g): return all(abst(g, b) >= (2.0 if min(g[3], b[3]) - max(g[1], b[1]) > .3 else .8) for b in FT.values())   # nicht in einer Zeile mit einem Funktionstext lesbar
def wort(g, key):   # steht in derselben Zeile dicht neben einem anderen Text (nur waagrechte Texte)
    return any(k != key and g[2] - g[0] > g[3] - g[1] and b[2] - b[0] > b[3] - b[1] and min(g[3], b[3]) - max(g[1], b[1]) > .3 and abst(g, b) < (.6 if k in FT else .4) for k, b in BOX.items())
fremd = [r for r in BOXR if r in HOF and (not eigen(r, BOX[KEY(R[r])]) or r.startswith("J") and not fern(BOX[KEY(R[r])]))] if (BOXR := [r for r in LOS if KEY(R[r]) in BOX]) else []
print("Referenz naeher am fremden Teil:", fremd)
for r in fremd: BOX.pop(KEY(R[r]))
dicht = []
for r in [r for r in LOS if KEY(R[r]) in BOX]:
    if wort(BOX[KEY(R[r])], KEY(R[r])): dicht.append(r); BOX.pop(KEY(R[r]))
print("Referenz liest sich mit Nachbartext als ein Wort:", dicht)
neu_ = [r for r in LOS if KEY(R[r]) not in BOX]; aus = []
for r in neu_:
    g = HOF.get(r) or LOS[r]; cx, cy = (g[0] + g[2]) / 2, (g[1] + g[3]) / 2; a = LOS[r]; ax, ay = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2; reich = max(g[2] - g[0], g[3] - g[1]) / 2 + 3.2
    ok = lambda q, r=r: not wort(q, KEY(R[r])) and (r not in HOF or eigen(r, q) and (not r.startswith("J") or fern(q)))
    if suche(R[r], ax, ay, 2.0, (0, 90), [x for x in HOF if x != r], ok=ok) or suche(R[r], cx, cy, reich, (0, 90), HOF, ok=ok) or suche(R[r], cx, cy, reich, (0, 90), HOF, schritt=.1, ok=ok): continue
    aus.append(r); R[r].SetVisible(False)
print("Referenzen unveraendert", len(bleibt), "| neu gesetzt", len(neu_) - len(aus), "| ausgeblendet", aus, "| Text ohne Platz", fehlt)
# ---- 4. Netznamen der Versorgungen auf der Messseite (F-15), Schreibweise wie in testpoint_matrix.csv
BS = pcbnew.B_SilkS; PADB = [q4(p.GetBoundingBox()) for f in fp.values() for p in f.Pads() if p.IsOnLayer(pcbnew.B_Cu) or p.GetDrillSizeX()] + [q4(v.GetBoundingBox()) for v in B.GetTracks() if v.GetClass() == "PCB_VIA" and not v.IsTented(pcbnew.B_Mask)]
PADB += [q4(g.GetBoundingBox()) for f in fp.values() for g in f.GraphicalItems() if g.GetLayer() == BS]   # Kreise um die Testpunkte
TB = [bb(f.Reference()) for f in fp.values() if f.Reference().IsVisible() and f.Reference().GetLayer() == BS]; ohne = []
for r, f in sorted(fp.items()):
    if TEIL or not r.startswith("TP"): continue
    n = f.Pads()[0].GetNetname().split("/")[-1]
    if n not in NETZN: continue
    t = pcbnew.PCB_TEXT(B); t.SetText(n); t.SetLayer(BS); t.SetMirrored(True); stil(t, 1.0, .15); B.Add(t); c = f.GetPosition(); cx, cy = T(c.x) - 40, T(c.y) - 30; g = bb(t); w, h = (g[2] - g[0]) / 2, (g[3] - g[1]) / 2; best = None; AND = [(T(o.GetPosition().x) - 40, T(o.GetPosition().y) - 30) for q_, o in fp.items() if q_.startswith('TP') and q_ != r]
    rand = lambda q, m: math.hypot(max(q[0] - m[0], m[0] - q[2], 0), max(q[1] - m[1], m[1] - q[3], 0))
    REFS = [bb(o.Reference()) for q_, o in fp.items() if q_.startswith('TP') and q_ != r and o.Reference().IsVisible() and o.Reference().GetLayer() == BS]
    for mehr, ref in ((1.5, 1.2), (.8, 1.2), (.8, .6)):
        for i in range(-30, 31):
            for k in range(-20, 21):
                x, y = cx + i * .2, cy + k * .2; q = (x - w, y - h, x + w, y + h); d = math.hypot(x - cx, (y - cy) * 1.0)
                if (best is None or d < best[0]) and q[0] > .8 and q[1] > .8 and q[2] < 199.2 and q[3] < 139.2 and not any(schnitt(q, o, .15) for o in PADB + TB) and all(rand(q, m) > rand(q, (cx, cy)) + mehr for m in AND) and all(abst(q, m) >= ref for m in REFS): best = (d, x, y)
        if best: break
    if best is None: ohne.append(r); B.Delete(t); continue
    p = t.GetPosition(); t.SetPosition(pcbnew.VECTOR2I(p.x + F(best[1] - (g[0] + g[2]) / 2), p.y + F(best[2] - (g[1] + g[3]) / 2))); TB.append(bb(t))
print("Netznamen unten ohne Platz", ohne)
tb = B.GetTitleBlock(); tb.SetTitle('ProBoter Signal-Multiplexer v2'); tb.SetRevision('A'); tb.SetDate('2026-12'); B.SetTitleBlock(tb)   # F-35: Job-Datei nennt sonst rev?
B.SetFileName(sys.argv[2]); pcbnew.SaveBoard(sys.argv[2], B)
