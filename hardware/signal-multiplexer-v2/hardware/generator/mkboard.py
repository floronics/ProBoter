"""Legt mux-v2.kicad_pcb aus dem Schaltplan an und schreibt Courtyards und Pads als JSON (Grundlage der Platzierung)."""
import sys, json, pcbnew, pcblib
d = sys.argv[1]; pcblib.create_board(d, "mux-v2", layers=4); b = pcblib.Board(d, "mux-v2", size=(200, 140), origin=(40, 30)); b.sync_footprints(prune=True); b.link_schematic()
o = {}
for r, f in b.fps.items():
    f.SetPosition(pcbnew.VECTOR2I(0, 0)); f.SetOrientationDegrees(0)
    c = f.GetCourtyard(pcbnew.F_CrtYd); bb = c.BBox() if c.OutlineCount() else f.GetBoundingBox(False)
    o[r] = dict(fp=str(f.GetFPID().GetLibItemName()), box=[round(pcbnew.ToMM(v), 2) for v in (bb.GetLeft(), bb.GetTop(), bb.GetRight(), bb.GetBottom())],
                pads=[(p.GetNumber(), round(pcbnew.ToMM(p.GetPosition().x), 2), round(pcbnew.ToMM(p.GetPosition().y), 2), p.GetNetname()) for p in f.Pads()])
json.dump(o, open(d + "/geo.json", "w")); b.board.Save(d + "/mux-v2.kicad_pcb"); print(len(o), "Footprints")
