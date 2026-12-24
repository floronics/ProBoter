"""Platine an eine geaenderte Netzliste angleichen, Leiterbahnen bleiben: sync.py <board> <netzliste.net> <ziel> [REF=x,y,winkel ...] [REF>x,y,winkel ...] [ALT~NEU@x0,y0,x1,y1 ...]   (KiCad-Python)
= setzt ein neues Bauteil, > verschiebt ein vorhandenes. Werte, Felder, Footprints der neuen Teile und Pad-Netze kommen aus der Netzliste (kicad-cli sch export netlist --format kicadsexpr)."""
import sys, re, pcbnew
src, nl, dst = sys.argv[1:4]; B = pcbnew.LoadBoard(src); F = pcbnew.FromMM; SYS = "C:/Program Files/KiCad/10.0/share/kicad/footprints/"; P = lambda x, y: pcbnew.VECTOR2I(F(x + 40), F(y + 30))
def lies(t):
    st = [[]]
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|([()])|([^\s()"]+)', t):
        if m[2] == "(": st.append([])
        elif m[2] == ")": x = st.pop(); st[-1].append(x)
        else: st[-1].append(m[1].replace('\\"', '"') if m[1] is not None else m[3])
    return st[0][0]
g = lambda l, k: next((x for x in l if isinstance(x, list) and x and x[0] == k), None); alle = lambda l, k: [x for x in l if isinstance(x, list) and x and x[0] == k]
N = lies(open(nl, encoding="utf-8").read()); K = {g(c, "ref")[1]: c for c in alle(g(N, "components"), "comp")}; PN = {(g(n, "ref")[1], g(n, "pin")[1]): g(x, "name")[1] for x in alle(g(N, "nets"), "net") for n in alle(x, "node")}
fp = {f.GetReference(): f for f in B.GetFootprints()}
NW = [a for a in sys.argv[4:] if "~" in a]; TM = pcbnew.ToMM
for a in sys.argv[4:]:
    if a in NW: continue
    r, z, w = re.fullmatch(r"(\w+)([=>])(.+)", a).groups(); x, y, rot = map(float, w.split(","))
    if z == "=":
        assert r not in fp, r; lib, name = g(K[r], "footprint")[1].split(":"); f = pcbnew.FootprintLoad("libs/mux.pretty" if lib == "mux" else SYS + lib + ".pretty", name); f.SetFPID(pcbnew.LIB_ID(lib, name)); f.SetReference(r); B.Add(f); fp[r] = f
        sp, ts = g(K[r], "sheetpath"), g(K[r], "tstamps")[1]; f.SetPath(pcbnew.KIID_PATH(g(sp, "tstamps")[1] + ts)); f.SetSheetname(g(sp, "names")[1])
        q = next((u for k, u in fp.items() if k != r and g(sp, "names")[1] == u.GetSheetname()), None); f.SetSheetfile(q.GetSheetfile() if q else "")
    f = fp[r]; f.SetPosition(P(x, y)); f.SetOrientationDegrees(rot); print("gesetzt" if z == "=" else "verschoben", r, x, y, rot)
assert set(K) >= {r for r in fp if not r.startswith("FID")}, sorted(set(fp) - set(K)); assert set(K) <= set(fp), sorted(set(K) - set(fp))
for r, f in fp.items():
    if r not in K: continue
    c = K[r]; v = g(c, "value")[1]
    if f.GetValue() != v: print(r, "Wert", f.GetValue(), "->", v); f.SetValue(v)
    for x in alle(g(c, "fields") or [], "field"):
        n, w = g(x, "name")[1], (x[2] if len(x) > 2 and isinstance(x[2], str) else "")
        if n in ("Footprint",): continue
        if f.HasField(n):
            if f.GetField(n).GetText() != w: print(r, n, f.GetField(n).GetText(), "->", w); f.GetField(n).SetText(w)
        elif w: q = pcbnew.PCB_FIELD(f, pcbnew.FIELD_T_USER, n); q.SetText(w); q.SetVisible(False); q.SetLayer(pcbnew.F_Fab); f.Add(q)
    for p in f.Pads():
        n = PN.get((r, p.GetNumber()))
        if n is None or p.GetNetname() == n: continue
        t = B.FindNet(n)
        if t is None: t = pcbnew.NETINFO_ITEM(B, n); B.Add(t)
        print(r, p.GetNumber(), p.GetNetname(), "->", n); p.SetNet(t)
for a in NW:   # ALT~NEU@x0,y0,x1,y1: Leiterbahnen im Rechteck wechseln das Netz
    m, k = a.split("@"); u, v = m.split("~"); x0, y0, x1, y1 = map(float, k.split(",")); z = B.FindNet(v); assert z, v; c = 0; ok = lambda p: x0 <= TM(p.x) - 40 <= x1 and y0 <= TM(p.y) - 30 <= y1
    for q in list(B.GetTracks()):
        if q.GetNetname() == u and ok(q.GetStart()) and ok(q.GetEnd()): q.SetNet(z); c += 1
    print(m, c, "Leitungen")
B.SetFileName(dst); pcbnew.SaveBoard(dst, B)
