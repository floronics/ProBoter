"""Namen der Testpunkte auf der Messseite (B.SilkS) sichtbar machen: naechste freie Stelle neben dem Punkt, nicht auf Pads, Bohrungen, Loetstopp-Oeffnungen oder anderem Text. tp_namen.py <board> <ziel>"""
import sys, math, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); F, T = pcbnew.FromMM, pcbnew.ToMM; ob = []; tp = []
for f in B.GetFootprints():
    for p in f.Pads():
        if p.IsOnLayer(pcbnew.B_Mask) or p.GetDrillSize().x: q = p.GetBoundingBox(); ob.append((T(q.GetLeft()), T(q.GetTop()), T(q.GetRight()), T(q.GetBottom())))
    for g in f.GraphicalItems():
        if g.GetLayer() == pcbnew.B_SilkS: q = g.GetBoundingBox(); ob.append((T(q.GetLeft()), T(q.GetTop()), T(q.GetRight()), T(q.GetBottom())))
    if f.GetReference().startswith("TP"): tp.append(f)
E = B.GetBoardEdgesBoundingBox(); e = (T(E.GetLeft()) + .8, T(E.GetTop()) + .8, T(E.GetRight()) - .8, T(E.GetBottom()) - .8)
free = lambda g, m=.15: g[0] > e[0] and g[1] > e[1] and g[2] < e[2] and g[3] < e[3] and all(g[0] - m >= c[2] or g[2] + m <= c[0] or g[1] - m >= c[3] or g[3] + m <= c[1] for c in ob)
fehlt = []
for f in tp:
    r = f.Reference(); c = f.GetPosition(); cx, cy = T(c.x), T(c.y); r.SetLayer(pcbnew.B_SilkS); r.SetVisible(True); r.SetMirrored(True); r.SetTextAngleDegrees(0); r.SetTextSize(pcbnew.VECTOR2I(F(1), F(1))); r.SetTextThickness(F(.15)); r.SetKeepUpright(True); r.SetPosition(c)
    q = r.GetEffectiveTextShape().BBox(); w, h = T(q.GetWidth()), T(q.GetHeight()); dx, dy = T(q.GetCenter().x) - cx, T(q.GetCenter().y) - cy; best = None
    for i in range(-24, 25):
        for k in range(-24, 25):
            x, y = cx + i * .2, cy + k * .2; g = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
            d = math.hypot(max(g[0] - cx, 0, cx - g[2]), max(g[1] - cy, 0, cy - g[3])) + .2 * math.hypot(x - cx, y - cy)
            if (best is None or d < best[0]) and free(g): best = (d, x, y, g)
    if best: r.SetPosition(pcbnew.VECTOR2I(F(best[1] - dx), F(best[2] - dy))); ob.append(best[3])
    else: fehlt.append(f.GetReference()); r.SetVisible(False)
B.SetFileName(sys.argv[2]); pcbnew.SaveBoard(sys.argv[2], B); print(len(tp), "Testpunkte, ohne Platz:", fehlt)
