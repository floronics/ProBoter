"""Platzierung ohne Kupfer aus einer fertigen Platine ziehen (Gate 3): Leiterbahnen, Vias und gefuellte Flaechen weg, Regelflaechen bleiben. abstand.py <board> <ziel>"""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1])
for t in list(B.GetTracks()): B.Delete(t)
for z in [z for z in B.Zones() if not z.GetIsRuleArea()]: B.Delete(z)
B.SetFileName(sys.argv[2]); pcbnew.SaveBoard(sys.argv[2], B); print("Teile", len(list(B.GetFootprints())), "Bahnen", len(list(B.GetTracks())), "Flaechen", len(list(B.Zones())))
