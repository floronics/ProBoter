"""Auflagen aus REVIEW-ARCH-01/PLACE-01 auf dem gefuellten Board pruefen: Kupfer an den BSP149-Paaren, Leitungen ueber Luecken in L2, 50-Ohm-Leitungen ohne Bezugsflaeche.
Aufruf (KiCad-Python): fable_checks.py <board> <bericht.json>"""
import sys, json, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); T = pcbnew.ToMM; X0, Y0 = 40, 30; out = {"bsp149": [], "spalt": {}, "rf_ohne_flaeche": []}
def poly(z, l):
    return z.GetFilledPolysList(l)
# --- Kupfer je Drain-Netz der BSP149 (Tab = Drain), alle Lagen
for f in B.GetFootprints():
    if "BSP149" in f.GetValue().upper():
        big = max(f.Pads(), key=lambda p: p.GetBoundingBox().GetWidth() * p.GetBoundingBox().GetHeight()); n = big.GetNetCode(); area = {}
        for z in B.Zones():
            if z.GetNetCode() != n or z.GetIsRuleArea(): continue
            for l in z.GetLayerSet().CuStack():
                a = poly(z, l).Area() / 1e12
                area[B.GetLayerName(l)] = round(area.get(B.GetLayerName(l), 0) + a / 100, 2)
        vias = sum(1 for t in B.GetTracks() if t.GetClass() == "PCB_VIA" and t.GetNetCode() == n)
        out["bsp149"].append({"ref": f.GetReference(), "netz": big.GetNetname(), "cm2": area, "summe_cm2": round(sum(area.values()), 2), "vias": vias})
# --- L2-Flaechen: Vereinigung aller gefuellten Zonen auf In1.Cu
L2 = pcbnew.In1_Cu; U = pcbnew.SHAPE_POLY_SET()
for z in B.Zones():
    if not z.GetIsRuleArea() and z.IsOnLayer(L2): U.BooleanAdd(poly(z, L2))
U.BuildBBoxCaches()   # ohne Zwischenspeicher prueft Contains jede Freistellung einzeln, das dauert ueber 10 min
rf = set()
for t in B.GetTracks():
    if t.GetClass() == "PCB_VIA": continue
    a, b = t.GetStart(), t.GetEnd(); L = max(1, int(T(t.GetLength()) / .1)); luft = lauf = 0
    for i in range(L + 1):
        p = pcbnew.VECTOR2I(int(a.x + (b.x - a.x) * i / L), int(a.y + (b.y - a.y) * i / L)); lauf = 0 if U.Contains(p, -1, 0, True) else lauf + 1; luft = max(luft, lauf)
    mm = luft * T(t.GetLength()) / (L + 1)
    if mm > 1.6:   # zusammenhaengend; kuerzer sind Freistellungen um Vias und Stifte
        n = t.GetNetname(); cls = t.GetNetClassName(); e = out["spalt"].setdefault(n, {"klasse": cls, "mm": 0, "lagen": [], "bei": [round(T(a.x) - X0, 1), round(T(a.y) - Y0, 1)]})
        e["mm"] = round(e["mm"] + mm, 1); ln = B.GetLayerName(t.GetLayer())
        if ln not in e["lagen"]: e["lagen"].append(ln)
        if "RF50" in cls or "ETH100" in cls: out["rf_ohne_flaeche"].append(n)
out["rf_ohne_flaeche"] = sorted(set(out["rf_ohne_flaeche"]))
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
paar = {}
for x in out["bsp149"]: paar.setdefault(x["ref"][:2], []).append(x["summe_cm2"])
out["paare"] = {k: round(sum(v), 1) for k, v in sorted(paar.items())}; out["paare_ok"] = all(v >= 6 for v in out["paare"].values()); json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("BSP149 cm2 je Paar", out["paare"], "erfuellt" if out["paare_ok"] else "ZU KLEIN")
print("L2 cm2", round(U.Area() / 1e14, 1), "Netze ueber Luecken", len(out["spalt"]), "RF ohne Flaeche", out["rf_ohne_flaeche"])
for n, e in sorted(out["spalt"].items(), key=lambda kv: -kv[1]["mm"]): print(" ", n, e["klasse"], e["mm"], "mm", "/".join(e["lagen"]), e["bei"])
