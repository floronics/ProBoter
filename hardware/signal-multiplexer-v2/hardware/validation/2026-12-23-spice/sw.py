import subprocess,sys,concurrent.futures as cf,numpy as np,os
NG=os.path.expanduser("~/tools/ngspice/ngspice-46/Spice64/bin/ngspice_con.exe")
T="""* switch {tag}
.model m vdmos nchan vto={vto} kp=180 rs=1m rd=1m rg=2 cgs=6.6n cgdmax=3n cgdmin=0.35n a=1 cjo=2n is=1e-12
Vs s0 0 {vin}
Bs 0 a i=min({ilim}, max(0,({vin}-v(a))*20))
Cb a x 1000u ic={vin}
Rb x 0 21m
Rk a d 60m
Lk d d2 0.3u
Vg g0 src pulse(0 11.8 20u 1u 1u {toff} 1)
Rpd g0 src 10k
Rg g0 g {rg}
M1 d2 g src src m
R1 src s1 20m
L1 s1 o 0.5u
Cl o y {cl}u ic=0
Ry y 0 20m
Rl o 0 {rl}
Cx o 0 1u ic=0
.options reltol=2e-3 method=gear
.control
tran 0.2u {tend} 0 0.5u uic
wrdata {tag}.txt v(d2) v(src) v(g) i(L1)
.endc
.end
"""
soaV=np.array([1,4.5,15,26,30,40,57]); soaI=np.array([700,700,200,115,50,15,6])
soaV1=np.array([1,2,5,10,15,20,30,57]); soaI1=np.array([400,400,170,90,16,8,3.2,0.5])
R=[.05,.25,.35]; tau=[50e-6,.8e-3,8e-3]
def run(c):
    tag="s_%s_%g_%g_%s"%(c["n"],c["cl"],c["rg"],c["vto"]); c=dict(c,tag=tag)
    open(tag+".cir","w").write(T.format(**c))
    subprocess.run([NG,"-b",tag+".cir"],capture_output=True,timeout=80)
    d=np.loadtxt(tag+".txt"); t=d[:,0]; vd,vs,g,i=d[:,1],d[:,3],d[:,5],d[:,7]
    vds=vd-vs; p=np.maximum(vds*i,0); dt=np.diff(t,prepend=t[0]); E=(p*dt).sum()
    T3=[0,0,0]; pk=0
    for k in range(len(t)):
        for j in range(3): T3[j]+=(p[k]*R[j]-T3[j])*(1-np.exp(-dt[k]/tau[j]))
        pk=max(pk,sum(T3))
    v=vs; vf=c["vin"]*0.9; r10=t[np.argmax(v>c["vin"]*.1)]; r90=t[np.argmax(v>vf)] if (v>vf).any() else float("nan")
    on=(p>0.1*p.max()); dur=dt[on].sum()
    u=np.max(i/np.interp(vds,soaV,soaI)); u1=np.max(i/np.interp(vds,soaV1,soaI1))
    return f"{c['n']:9} CL={c['cl']:5}uF Rg={c['rg']/1e3:4.1f}k Vth={c['vto']} tr={1e6*(r90-r10):6.1f}us Ipk={i.max():6.1f}A Ppk={p.max():6.0f}W E={E*1e3:6.1f}mJ dauer={dur*1e6:5.0f}us dTj={pk:5.1f}K SOA100us={100*u:4.0f}% SOA1ms={100*u1:5.0f}%"
C=[]
for rg in (1500,4300,18000):
    for cl in (1,100,470,1000): C.append(dict(n="B30V",vin=30,ilim=2,rg=rg,cl=cl,rl=15,vto=3.0,toff="3m",tend="2.5m"))
    C.append(dict(n="kurz30V",vin=30,ilim=2,rg=rg,cl=1,rl=0.02,vto=3.0,toff="3m",tend="2.5m"))
    C.append(dict(n="A8V",vin=8,ilim=5,rg=rg,cl=470,rl=1.6,vto=3.0,toff="3m",tend="2.5m"))
with cf.ThreadPoolExecutor(6) as ex:
    for s in ex.map(run,C): print(s)
