"""Polzeichen an J802 waagrecht und 1,5 mm hoch, gleich der Fassung in libs/mux.pretty (F-44): umbau_polzeichen.py <angenommene platine> <ausgabe>   (KiCad-Python)
Aendert nur Lage, Winkel, Groesse und Strich der zwei Texte. Kupfer und Fuellung bleiben."""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); f = B.FindFootprintByReference("J802"); h = pcbnew.FOOTPRINT(pcbnew.FootprintLoad("libs/mux.pretty", "AMASS_XT60PB-F_Vertical")); h.SetPosition(f.GetPosition()); h.SetOrientation(f.GetOrientation())
Z = lambda x: {t.GetText(): t for t in x.GraphicalItems() if t.GetClass() == "PCB_TEXT" and t.GetLayer() == pcbnew.F_SilkS and t.GetText() in "+-"}
alt, neu = Z(f), Z(h); assert set(alt) == set(neu) == {"+", "-"}
for k, t in neu.items():
    u = alt[k]; u.SetPosition(t.GetPosition()); u.SetTextAngle(t.GetTextAngle()); u.SetTextSize(t.GetTextSize()); u.SetTextThickness(t.GetTextThickness()); print(k, round(pcbnew.ToMM(u.GetX()) - 40, 3), round(pcbnew.ToMM(u.GetY()) - 30, 3), "Winkel", u.GetTextAngleDegrees())
assert alt["-"].GetTextAngleDegrees() % 180 == 0
pcbnew.SaveBoard(sys.argv[2], B)
