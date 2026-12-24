"""Impedanz der Leitungen auf L1 ueber L2 (JLC04161H-7628: Prepreg 0,2104 mm, er 4,4, Kupfer 35 um, Loetstopp 20 um mit er 3,8). 2D-Laplace-Loesung auf 10-um-Raster."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def Z(w, gap=None, pair=None, h=.2104, t=.035, er=4.4, erm=3.8, tm=.02, dx=.01):
    W, H = 3.2, 1.6; nx = int(W / dx) + 1; ny = int(H / dx) + 1; x = np.arange(nx) * dx - W / 2; y = np.arange(ny) * dx
    def solve(air):
        eps = np.ones((ny, nx))
        if not air: eps[y < h - 1e-9] = er; eps[(y >= h - 1e-9) & (y < h + tm)] = erm
        V = np.zeros((ny, nx)); fix = np.zeros((ny, nx), bool); fix[0] = fix[-1] = True; fix[:, 0] = fix[:, -1] = True; cu = np.where((y >= h - 1e-9) & (y <= h + t + 1e-9))[0]
        if pair is None: C = [(np.abs(x) <= w / 2 + 1e-9, 1.)]; edge = w / 2
        else: c = (pair + w) / 2; C = [(np.abs(x - c) <= w / 2 + 1e-9, 1.), (np.abs(x + c) <= w / 2 + 1e-9, -1.)]; edge = pair / 2 + w
        if gap: C.append((np.abs(x) >= edge + gap - 1e-9, 0.))
        for m, v in C:
            for j in cu: V[j, m] = v; fix[j, m] = True
        idx = np.arange(nx * ny).reshape(ny, nx); ec = eps[:-1, :-1]; gh = np.zeros((ny, nx - 1)); gh[:-1] += ec / 2; gh[1:] += ec / 2; gv = np.zeros((ny - 1, nx)); gv[:, :-1] += ec / 2; gv[:, 1:] += ec / 2
        a = np.r_[idx[:, :-1].ravel(), idx[:-1].ravel()]; b = np.r_[idx[:, 1:].ravel(), idx[1:].ravel()]; g = np.r_[gh.ravel(), gv.ravel()]
        A = sp.coo_matrix((np.r_[-g, -g], (np.r_[a, b], np.r_[b, a])), shape=(nx * ny,) * 2).tocsr(); A = A - sp.diags(np.asarray(A.sum(1)).ravel()); f = fix.ravel(); v = V.ravel(); v[~f] = sl.spsolve(A[~f][:, ~f].tocsc(), -A[~f][:, f] @ v[f]); return .5 * v @ (A @ v)
    k = 2 if pair is None else .5; Ca, Cd = k * solve(True), k * solve(False); return 1 / (2.998e8 * 8.854e-12 * np.sqrt(Ca * Cd)), Cd / Ca
if __name__ == "__main__":
    for a in ((.33, None, None), (.33, .2, None), (.21, None, .15), (.21, .2, .15), (.17, .2, .15)): print("Breite %.2f, GND-Abstand %s, Paarspalt %s: Z = %.1f Ohm, er_eff = %.2f" % (*a, *Z(*a)))
