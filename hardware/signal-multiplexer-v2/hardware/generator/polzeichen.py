"""Polzeichen auf der Platine (F-44, F-54): polzeichen.py <board>   (KiCad-Python)
Ein Minuszeichen im Bestueckungsdruck, das mit dem Bauteil um 90 Grad gedreht ist, wird als senkrechter Strich gedruckt. DRC und Druckpruefung melden das nicht. Exit 1 bei Fund."""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); T = [("Platine", t) for t in B.GetDrawings()] + [(f.GetReference(), t) for f in B.GetFootprints() for t in f.GraphicalItems()]
T = [(r, t) for r, t in T if t.GetClass() == "PCB_TEXT" and t.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS) and t.IsVisible() and t.GetText().strip() in ("-", "\u2212", "+")]
minus = [(r, t) for r, t in T if t.GetText().strip() != "+"]; schief = [(r, t.GetTextAngleDegrees()) for r, t in minus if min(t.GetTextAngleDegrees() % 180, 180 - t.GetTextAngleDegrees() % 180) > 1]
print(len(T), "Polzeichen, davon", len(minus), "Minus, nicht waagrecht:", schief); sys.exit(bool(schief) or not minus)
