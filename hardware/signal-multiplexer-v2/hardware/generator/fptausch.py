"""Footprints auf einer fertigen Platine gegen die Fassung aus libs/mux.pretty tauschen, Lage, Netze, Felder und Verknuepfung bleiben: fptausch.py <board> <ziel> REF=NAME ..."""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1])
for a in sys.argv[3:]:
    r, n = a.split("="); f = B.FindFootprintByReference(r); g = pcbnew.FootprintLoad("libs/mux.pretty", n)
    P = {p.GetNumber(): (p.GetPosition(), p.GetSize(), p.GetDrillSize()) for p in f.Pads()}; h = pcbnew.FOOTPRINT(g); h.SetFPID(pcbnew.LIB_ID("mux", n)); h.SetPosition(f.GetPosition()); h.SetOrientation(f.GetOrientation())
    assert not f.IsFlipped() and {p.GetNumber(): (p.GetPosition(), p.GetSize(), p.GetDrillSize()) for p in h.Pads()} == P, (r, "Pads weichen ab")
    alt = [t for t in f.GraphicalItems() if t.GetClass() == "PCB_TEXT" and t.GetLayer() == pcbnew.F_SilkS]; neu = [t for t in h.GraphicalItems() if t.GetClass() == "PCB_TEXT" and t.GetLayer() == pcbnew.F_SilkS]
    for t in neu:
        for u in alt:
            if u.GetText() == t.GetText(): u.SetPosition(t.GetPosition()); u.SetTextSize(t.GetTextSize()); u.SetTextThickness(t.GetTextThickness())
    f.SetFPID(pcbnew.LIB_ID("mux", n)); f.SetLibDescription(h.GetLibDescription()); print(r, n, len(alt), "Zeichen angepasst")
pcbnew.SaveBoard(sys.argv[2], B)
