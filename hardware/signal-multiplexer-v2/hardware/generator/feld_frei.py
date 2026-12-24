"""Seriennummernfeld freihalten: Masse-Vias aus dem Feld an seinen linken und rechten Rand schieben.
Aufruf (KiCad-Python): feld_frei.py <board> <ziel>"""
import sys, pcbnew, board
F, T = pcbnew.FromMM, pcbnew.ToMM; X1, Y1, X2, Y2 = board.FELD; B = pcbnew.LoadBoard(sys.argv[1]); n = 0
for t in list(B.GetTracks()):
    if t.GetClass() != "PCB_VIA": continue
    x, y = T(t.GetPosition().x) - board.OX, T(t.GetPosition().y) - board.OY
    if X1 - .35 < x < X2 + .35 and Y1 - .35 < y < Y2 + .35:
        assert t.GetNetname() in ("GND", "GND24"), t.GetNetname()
        t.SetPosition(pcbnew.VECTOR2I(F((X1 - .4 if t.GetNetname() == "GND24" else X2 + .5) + board.OX), t.GetPosition().y)); n += 1
B.SetFileName(sys.argv[2]); pcbnew.SaveBoard(sys.argv[2], B); print("verschoben", n)
