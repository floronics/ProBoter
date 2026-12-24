"""Bestueckungsdruck: Beschriftung der Anschluesse (L8), Spannungsgrenzen, Lage der Module, Platz fuer die Seriennummer.
Jede Beschriftung sucht sich die naechste freie Stelle neben ihrem Bauteil (nicht auf Hoefen, Pads oder anderem Text)."""
import pcbnew, math
SN = (190.0, 116.0)  # Mitte des 8x8-mm-Felds fuer den JLCPCB-Code
LAB = {"J502": "DUT-GND", "J503": "GEN IN\nmax. 12 V", "J602": "ZUSATZ-C A", "J702": "ZUSATZ-C B", "J603": "DUT A\n8 V 5 A", "J703": "DUT B\n30 V 2 A", "J802": "LAST\n30 V 8 A",
       "J901": "24 V IN\n+  GND", "J902": "NOT-HALT\nÖffner", "SW1001": "RESET", "JP801": "PGND-GND", "JP601": "JP601", "JP602": "JP602", "JP701": "JP701", "JP702": "JP702", "J601": "PSU-A IN\n8 V 5 A", "J701": "PSU-B IN\n30 V 2 A", "J801": "DUT OUT\n30 V 8 A", "J1201": "LAN",
       "D905": "5V", "D1002": "STATUS", "D802": "LAST", "D603": None}
def draw(b, text):
    T = pcbnew.ToMM; F = pcbnew.FromMM; o = b.pt(0, 0); X = lambda v: T(v - o.x); Y = lambda v: T(v - o.y)
    X0, Y0 = T(o.x), T(o.y)
    def rect(x0, y0, x1, y1, fill, w, layer=pcbnew.F_SilkS):
        s = pcbnew.PCB_SHAPE(b.board, pcbnew.SHAPE_T_RECT); s.SetLayer(layer); s.SetStart(b.pt(x0, y0)); s.SetEnd(b.pt(x1, y1)); s.SetFilled(fill); s.SetWidth(F(w)); b.board.Add(s)
    rect(SN[0] - 4, SN[1] - 4, SN[0] + 4, SN[1] + 4, True, 0)
    box = {}
    for r, f in b.fps.items():
        if r.startswith("TP"): continue
        f.BuildCourtyardCaches(); q = f.GetCourtyard(pcbnew.F_CrtYd).BBox(); box[r] = (X(q.GetLeft()), Y(q.GetTop()), X(q.GetRight()), Y(q.GetBottom()))
    ob = list(box.values()) + [(SN[0] - 4.6, SN[1] - 4.6, SN[0] + 4.6, SN[1] + 6.7)]; miss = []
    def put(s, x, y, size, rot, bold=False):
        t = text(b, s, x, y, size=size, rot=rot, bold=bold); q = t.GetEffectiveTextShape().BBox(); g = (X(q.GetLeft()), Y(q.GetTop()), X(q.GetRight()), Y(q.GetBottom())); return t, g
    def free(g, m=.12): return g[0] > .6 and g[1] > .6 and g[2] < 199.4 and g[3] < 139.4 and all(g[0] - m >= c[2] or g[2] + m <= c[0] or g[1] - m >= c[3] or g[3] + m <= c[1] for c in ob)
    def label(r, s, size=1.0, reach=9):
        x0, y0, x1, y1 = box[r]; cx, cy = (x0 + x1) / 2, max(1, min(139, (y0 + y1) / 2))
        for z in (size, .8):
            for rot in (0, 90):
                t, g = put(s, 0, 0, z, rot); w, h = g[2] - g[0], g[3] - g[1]; dx, dy = (g[0] + g[2]) / 2, (g[1] + g[3]) / 2; best = None; n = int(reach / .4)
                for i in range(-n - 20, n + 21):
                    for k in range(-n - 20, n + 21):
                        x, y = cx + i * .4, cy + k * .4; d = max(x0 - x - w / 2, x - w / 2 - x1, y0 - y - h / 2, y - h / 2 - y1)
                        if d < 0 or d > reach: continue
                        c = d * 2 + math.hypot(x - cx, y - cy) * .3
                        if (best is None or c < best[0]) and free((x - w / 2, y - h / 2, x + w / 2, y + h / 2)): best = (c, x, y)
                if best and best[0] < 14:
                    t.SetPosition(b.pt(best[1] - dx, best[2] - dy)); ob.append((best[1] - w / 2, best[2] - h / 2, best[1] + w / 2, best[2] + h / 2)); return
                b.board.Remove(t)
        miss.append(r)
    def fest(s, x, y, size, rot=0, bold=False):   # fester Platz direkt am Anschluss
        t, g = put(s, 0, 0, size, rot, bold); w, h = g[2] - g[0], g[3] - g[1]; dx, dy = (g[0] + g[2]) / 2, (g[1] + g[3]) / 2
        for d in [0] + [s_ * k * .2 for k in range(1, 16) for s_ in (1, -1)]:
            for e in (0, .3, .6, .9, 1.2):
                X_, Y_ = (x + d, y + e) if rot == 0 else (x + e, y + d)
                if free((X_ - w / 2, Y_ - h / 2, X_ + w / 2, Y_ + h / 2), .05): t.SetPosition(b.pt(X_ - dx, Y_ - dy)); ob.append((X_ - w / 2, Y_ - h / 2, X_ + w / 2, Y_ + h / 2)); return
        b.board.Remove(t); miss.append((s, round(x, 1), round(y, 1), round(w, 2), round(h, 2)))
    pad = lambda r, n: next((X(p.GetPosition().x), Y(p.GetPosition().y)) for p in b.fps[r].Pads() if p.GetNumber() == str(n))
    for i in "1234":
        fest(f"PROBE {i}", box[f"J{i}01"][0] - 1.0, 4.4, 1.0, 90, True); fest(f"SCOPE {i}", box[f"J{i}02"][2] + 1.0, 4.4, 1.0, 90, True)
        r = f"J{i}03"
        for n, s in enumerate(("5V", "SW", "RSV", "GND"), 1): fest(s, pad(r, n)[0], box[r][3] + .6, .8)
        fest(f"HEAD {i}\nRSV\n3,3 V", box[f"K{i}01"][2] + 2.45, 12.0, .8, 0, True)
    for n, s in enumerate(("HI", "LO", "SHI", "SLO"), 1): fest(s, box["J501"][2] + .75, pad("J501", n)[1], .8, 90)
    fest("DMM 30 V", box["J501"][2] + 2.15, 18.6, .8, 90, True)
    order = [r for r in LAB if LAB[r] and r in box]
    for r in order: label(r, LAB[r])
    # Pico-Umriss mit USB-Seite: Modul 51 x 21 mm ueber J1001/J1002, USB zur rechten Kante
    a = b.fps.get("J1001")
    if a:
        q = [p.GetPosition() for p in a.Pads()] + [p.GetPosition() for p in b.fps["J1002"].Pads()]; xs = [X(p.x) for p in q]; ys = [Y(p.y) for p in q]; cy = (min(ys) + max(ys)) / 2
        LAB["J1001"] = "PICO 2 H  USB →"; label("J1001", "PICO 2 H: USB zur Kante", 1.0, 12)
    for s, sz in (("ProBoter Signal-Multiplexer v2\nmux-v2 Rev. A  2026-12", 1.2), ("Alle Signale max. 30 V SELV", 1.0)):
        t, g = put(s, 0, 0, sz, 0, True); w, h = g[2] - g[0], g[3] - g[1]; dx, dy = (g[0] + g[2]) / 2, (g[1] + g[3]) / 2; ok = False
        for y in [v * .5 for v in range(4, 276)]:
            for x in [v * .5 for v in range(4, 396)]:
                if free((x, y, x + w, y + h), .4): t.SetPosition(b.pt(x + w / 2 - dx, y + h / 2 - dy)); ob.append((x, y, x + w, y + h)); ok = True; break
            if ok: break
        if not ok: b.board.Remove(t); miss.append(s[:20])
    b.silk_frei = [(SN[0] - 4.7 + X0, SN[1] - 4.7 + Y0, SN[0] + 4.7 + X0, SN[1] + 6.8 + Y0)]
    import sys; print("ohne Platz im Bestückungsdruck:", miss, file=sys.stderr)
