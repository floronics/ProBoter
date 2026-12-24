"""Einzelne Vias entfernen: via_weg.py <board> <ziel> NETZ@x,y ...   (mm ab Platinenecke, Fang 0,05 mm)"""
import sys, pcbnew, board
B = pcbnew.LoadBoard(sys.argv[1]); T = pcbnew.ToMM
for a in sys.argv[3:]:
    n, q = a.rsplit("@", 1); x, y = map(float, q.split(",")); t = [t for t in B.GetTracks() if t.GetClass() == "PCB_VIA" and t.GetNetname() == n and abs(T(t.GetPosition().x) - board.OX - x) < .05 and abs(T(t.GetPosition().y) - board.OY - y) < .05]
    assert len(t) == 1, (a, len(t)); B.Remove(t[0]); print("entfernt", a)
B.SetFileName(sys.argv[2]); pcbnew.SaveBoard(sys.argv[2], B)
