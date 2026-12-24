"""Schalter aus: K_PSU schliesst auf geladenen 1000-uF-Kondensator (Fable F1 Nr. 8). Mit und ohne PNP-Abschaltung; dazu Ein- und Ausschalten."""
import subprocess,os,numpy as np,concurrent.futures as cf
NG=os.path.expanduser("~/tools/ngspice/ngspice-46/Spice64/bin/ngspice_con.exe")
def net(vto,vin,pnp,cl,rl,mode,rg):
    drv = "" if mode=="step" else "Sd vp e cd 0 so\n.model so sw vt=0.5 vh=0.1 ron=60 roff=1000meg\nVp vp src 11.8\nVcd cd 0 pulse(0 1 100u 1u 1u 1m 9)\n"
    sw = "Vc c 0 pulse(0 1 20u 50n 50n 1 2)" if mode=="step" else "Vc c 0 1"
    p = "D9 g ge d1\nQ9 src e ge q1\n" if pnp else ""
    return f"""* {mode}
.model m vdmos nchan vto={vto} kp=180 rs=1m rd=1m rg=2 cgs=6.6n cgdmax=3n cgdmin=0.35n a=1 cjo=2n is=1e-12
.model q1 pnp is=1.4e-14 bf=100 cje=8p cjc=5p tf=0.4n tr=50n vaf=30 ikf=0.1
.model d1 d is=2.5n n=1.75 rs=0.6 cjo=4p tt=5n
Va a0 0 {vin}
Ra a0 a 30m
La a a1 0.3u
Sx a1 d c 0 sw
.model sw sw vt=0.5 vh=0.1 ron=0.02 roff=100meg
{sw}
{drv}Rpd e src 10k
Rg e g {rg}
{p}M1 d g src src m
R1 src s1 20m
L1 s1 o 0.5u
Cl o y {cl}u ic=0
Ry y 0 20m
Rl o 0 {rl}
.options reltol=1e-3 method=gear
.control
tran 20n {"300u" if mode=="step" else "1.6m"} 0 {"20n" if mode=="step" else "200n"} uic
wrdata st_{mode}_{vto}_{int(pnp)}_{rg}.txt v(d) v(src) v(g) i(L1) v(e)
.endc
.end
"""
def run(c):
    mode,vto,pnp,rg=c; f=f"st_{mode}_{vto}_{int(pnp)}_{rg}"; open(f+".cir","w").write(net(vto,30,pnp,1,15,mode,rg)); r=subprocess.run([NG,"-b",f+".cir"],capture_output=True,text=True,timeout=90)
    if not os.path.exists(f+".txt"): return f+" FEHLER "+(r.stdout+r.stderr)[-300:]
    d=np.loadtxt(f+".txt"); t=d[:,0]; vd,s,g,i,e=d[:,1],d[:,3],d[:,5],d[:,7],d[:,9]; vgs=g-s
    if mode=="step": return f"{f:24} Vgs max {vgs.max():5.2f} V, Ausgang max {s.max():6.2f} V, I max {i.max():6.2f} A, Leitdauer {1e6*np.diff(t,prepend=0)[s>1].sum():5.1f} us"
    o=t>1.1e-3; tf=t[o][np.argmax(vgs[o]<2.0)]-1.1e-3; ueb=(e-g).max(); return f"{f:24} Vgs ein {vgs[(t>0.9e-3)&(t<1.05e-3)].mean():5.2f} V, Abschalten bis Vgs<2 V {1e6*tf:6.1f} us, V(Treiber-Gate) max {ueb:5.2f} V, Vgs Ruhe {vgs[-5:].mean():4.2f} V"
C=[("step",v,p,rg) for v in (2.1,3.0) for p in (False,True) for rg in (18000,1450)]+[("puls",3.0,p,rg) for p in (False,True) for rg in (18000,1450)]
with cf.ThreadPoolExecutor(6) as ex:
    for s in ex.map(run,C): print(s)
