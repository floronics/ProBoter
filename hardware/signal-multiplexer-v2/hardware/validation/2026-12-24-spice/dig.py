"""Strom im Durchgangstest bei -30 bis +30 V, mit Messzweig (R103, Klemme D102): dig.py <arbeitsordner>
Alte Werte 100 Ohm / 10 kOhm, neue Werte 120 Ohm / 22 kOhm. Vth -2,1 V = ungünstigster BSP149 bei 25 °C, -2,38 V = derselbe bei 100 °C (-3,7 mV/K)."""
import subprocess, re, sys, os
NG = os.path.expanduser("~/tools/ngspice/ngspice-46/Spice64/bin/ngspice_con.exe"); A = sys.argv[1]
T = """* DIG limiter plus measuring branch
.model dm nmos(level=1 vto={v} kp=0.42 lambda=0.002 rd=0.3 rs=0.3)
.model db d(is=1e-14 rs=0.2)
Vp p 0 0
M1 p g1 s1 s1 dm w=1u l=1u
R1 s1 s2 {r}
M2 l g2 s2 s2 dm w=1u l=1u
Rg1 g1 s2 100
Rg2 g2 s1 100
D1 s1 p db
D2 s2 l db
Rsw l 0 7
Rm p f {m}
Da f v33 db
Db 0 f db
V3 v33 0 3.3
.dc Vp -30 30 60
.print dc i(Vp)
.end
"""
print("R102/Ohm  R103   Vth/V   I bei -30 V  I bei +30 V  (mA, Grenze 20)")
for r, m in ((100, "10k"), (120, "10k"), (120, "22k")):
    for v in (-2.1, -2.38, -1.4, -1.0):
        f = os.path.join(A, "dig.cir"); open(f, "w").write(T.format(v=v, r=r, m=m))
        x = subprocess.run([NG, "-b", f], capture_output=True, text=True).stdout
        w = [abs(float(l.split()[2])) * 1e3 for l in x.splitlines() if re.match(r"^[01]\s", l)]; assert len(w) == 2, x
        print(f"{r:8}  {m:4}  {v:6}  {w[0]:11.1f}  {w[1]:11.1f}  {'ok' if max(w) < 20 else 'ZU HOCH'}")
