"""Bestueckungsdruck auf der fertigen Platine berichtigen: silk_fix.py <board> <ziel>
1. HEAD: Pinliste statt Einzeltexte (bei HEAD 2 und 3 stand RSV unter dem GND-Pin). 2. ZUSATZ-C: Polaritaet und Grenzwert. 3. J602/J702: Referenz vom Nachbartext trennen."""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); F, T = pcbnew.FromMM, pcbnew.ToMM; P = lambda x, y: pcbnew.VECTOR2I(F(x + 40), F(y + 30)); fp = B.FindFootprintByReference
def pad(r, n): p = next(p for p in fp(r).Pads() if p.GetNumber() == n).GetPosition(); return T(p.x) - 40, T(p.y) - 30
def neu(s, x, y, z=.8, fett=False, links=False, zeile=1.0):
    t = pcbnew.PCB_TEXT(B); t.SetText(s); t.SetLayer(pcbnew.F_SilkS); t.SetTextSize(pcbnew.VECTOR2I(F(z), F(z))); t.SetTextThickness(F(.16 if fett else .13 if z < 1 else .15)); t.SetBold(fett); t.SetTextThickness(F(.16 if fett else .13 if z < 1 else .15))
    t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT if links else pcbnew.GR_TEXT_H_ALIGN_CENTER); t.SetLineSpacing(zeile); t.SetPosition(P(x, y)); B.Add(t); return t
alt = [t for t in B.GetDrawings() if t.GetClass() == "PCB_TEXT" and t.GetLayer() == pcbnew.F_SilkS]
for t in alt:
    s = t.GetText(); x, y = T(t.GetPosition().x) - 40, T(t.GetPosition().y) - 30
    if (s in ("5V", "SW", "RSV", "GND") and y < 12) or s.startswith("HEAD ") or s.startswith("ZUSATZ-C"): B.Delete(t)
    elif s.startswith("Alle Signale"): t.SetPosition(P(x, y + 1.55))
for i in "1234":
    x = {"1": 69.3, "2": 105.8, "3": 142.35, "4": 180.2}[i]; neu(f"HEAD {i}\n1 5V\n2 SW\n3 RSV\n 3,3 V\n4 GND", x, 11.0, .8, True, True, .8)
for r, n in (("J602", "A"), ("J702", "B")):
    (x1, _), (x2, _) = pad(r, "1"), pad(r, "2"); f = fp(r); f.BuildCourtyardCaches(); top = T(f.GetCourtyard(pcbnew.F_CrtYd).BBox().GetTop()) - 30
    neu("+", x1, top - .75, 1.2); neu("-", x2, top - .75, 1.2); neu(f"ZUSATZ-C {n}\nmax. 30 V", (x1 + x2) / 2, top - 3.0, 1.0)
    q = f.Reference().GetPosition(); f.Reference().SetPosition(pcbnew.VECTOR2I(q.x, q.y - F(1.65)))
pcbnew.SaveBoard(sys.argv[2], B)
