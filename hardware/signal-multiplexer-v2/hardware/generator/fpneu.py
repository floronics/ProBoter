"""Footprints auf der gerouteten Platine durch die Fassung aus einer Bibliothek ersetzen, auch mit geaenderten Pads.
Lage, Netze, Felder, Textlage und Verknuepfung zum Schaltplan bleiben. Aufruf (KiCad-Python): fpneu.py <board> <ziel> REF=Bibliothek:Name ...
Pads duerfen sich in Groesse und Bohrung aendern, nicht in Nummer und Mitte (Abweichung nur mit +verschoben hinter dem Namen)."""
import sys, os, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); T = pcbnew.ToMM; SYS = "C:/Program Files/KiCad/10.0/share/kicad/footprints/"
for a in sys.argv[3:]:
    r, n = a.split("=", 1); frei = n.endswith("+verschoben"); n = n.removesuffix("+verschoben"); lib, name = n.split(":"); f = B.FindFootprintByReference(r); g = pcbnew.FootprintLoad("libs/mux.pretty" if lib == "mux" else SYS + lib + ".pretty", name); assert f and g, a
    h = pcbnew.FOOTPRINT(g); h.SetFPID(pcbnew.LIB_ID(lib, name)); h.SetPosition(f.GetPosition()); h.SetOrientation(f.GetOrientation()); assert not f.IsFlipped()
    P = {}; [P.setdefault(p.GetNumber(), []).append(p) for p in f.Pads()]
    for p in h.Pads():
        q = P.get(p.GetNumber()); assert q, (r, "Pad fehlt", p.GetNumber()); d = min(T((p.GetPosition() - x.GetPosition()).EuclideanNorm()) for x in q); assert frei or d < .002, (r, p.GetNumber(), "Mitte weicht ab", d)
        p.SetNet(q[0].GetNet()); p.SetPinFunction(q[0].GetPinFunction()); p.SetPinType(q[0].GetPinType()); p.SetLocalZoneConnection(q[0].GetLocalZoneConnection())
    assert {p.GetNumber() for p in h.Pads()} == set(P), (r, "Padnummern")
    for k in ("SetPath", "SetSheetname", "SetSheetfile", "SetAttributes", "SetLocked"): getattr(h, k)(getattr(f, k.replace("Set", "Is" if k == "SetLocked" else "Get", 1))())
    for u in f.GetFields():
        w = h.Reference() if u.IsReference() else h.Value() if u.IsValue() else h.GetField(u.GetName()) if h.HasField(u.GetName()) else None
        if w is None: w = pcbnew.PCB_FIELD(h, u.GetId() if hasattr(u, "GetId") else pcbnew.FIELD_T_USER, u.GetName()); h.Add(w); w = h.GetField(u.GetName())
        w.SetText(u.GetText()); w.SetVisible(u.IsVisible()); w.SetLayer(u.GetLayer()); w.SetAttributes(u.GetAttributes()); w.SetPosition(u.GetPosition())
    grp = f.GetParentGroup(); B.Remove(f); B.Add(h)
    if grp: grp.AddItem(h)
    print(r, n, "Bohrung", sorted({(round(T(p.GetDrillSize().x), 2)) for p in h.Pads()}))
B.SetFileName(sys.argv[2]); pcbnew.SaveBoard(sys.argv[2], B)
