"""Geskriptete Leitungen einzelner Netze aus highspeed.py auf einem fertigen Board erneuern: nachtrag.py <board> <netz,netz> <ziel>  (KiCad-Python)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew, spec, board, highspeed, route
def main(src, nets, dst):
    B = pcbnew.LoadBoard(src); F = pcbnew.FromMM; nm = route.names(B); inv = {v: k for k, v in nm.items()}; P = lambda x, y: pcbnew.VECTOR2I(F(x + board.OX), F(y + board.OY)); T, V = highspeed.tracks()
    pads = {(f.GetReference(), p.GetNumber()): p for f in B.GetFootprints() for p in f.Pads()}
    def snap(n, q):
        for r, k in spec.NETS[n]:
            c = pads[(r, k)].GetPosition()
            if abs(pcbnew.ToMM(c.x) - board.OX - q[0]) < .03 and abs(pcbnew.ToMM(c.y) - board.OY - q[1]) < .03: return c
        return P(*q)
    for t in [t for t in B.GetTracks() if nm.get(t.GetNetname()) in nets]: B.Delete(t)
    for n, l, w, p in T:
        if n in nets:
            for a, b in zip(p, p[1:]): t = pcbnew.PCB_TRACK(B); t.SetStart(snap(n, a)); t.SetEnd(snap(n, b)); t.SetWidth(F(w)); t.SetLayer({"F": pcbnew.F_Cu, "3": pcbnew.In2_Cu, "B": pcbnew.B_Cu}[l]); t.SetNet(B.FindNet(inv[n])); B.Add(t)
    for n, x, y in V:
        if n in nets: v = pcbnew.PCB_VIA(B); v.SetPosition(P(x, y)); v.SetWidth(F(.6)); v.SetDrill(F(.3)); v.SetNet(B.FindNet(inv[n])); B.Add(v)
    B.SetFileName(dst); pcbnew.SaveBoard(dst, B); print("Nachtrag:", ", ".join(nets))
if __name__ == "__main__": main(sys.argv[1], set(sys.argv[2].split(",")), sys.argv[3])
