"""Ueberfluessige Vias und Stummel aus dem DRC-Bericht entfernen: prune.py <board> <drc.json> <ziel>   (Rueckgabe 0: nichts zu tun, 3: geaendert)"""
import json, sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); r = json.load(open(sys.argv[2], encoding="utf-8")); T = {t.m_Uuid.AsString(): t for t in B.GetTracks()}
u = {v["items"][0]["uuid"] for v in r["violations"] if v["type"] in ("via_dangling", "track_dangling")} & set(T)
P = {(t.GetPosition().x, t.GetPosition().y, t.GetNetname()) for k, t in T.items() if k in u and t.GetClass() == "PCB_VIA"}
for k in u: print("entfernt", T[k].GetClass(), T[k].GetNetname(), pcbnew.ToMM(T[k].GetPosition().x) - 40, pcbnew.ToMM(T[k].GetPosition().y) - 30); B.Delete(T[k])
if u: B.SetFileName(sys.argv[3]); pcbnew.SaveBoard(sys.argv[3], B)
sys.exit(3 if u else 0)
