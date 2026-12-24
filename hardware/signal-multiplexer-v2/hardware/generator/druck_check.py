"""Bestueckungsdruck an den Gerber-Daten pruefen, nicht im Editor (F-25, F-31): druck_check.py <board>   (KRT-Python mit shapely)
Plottet Druck (ohne Abzug der Loetstoppoeffnungen) und Loetstopp beider Seiten als Gerber und misst jede Ueberdeckung und den kleinsten Abstand. Fehler ist jede Ueberdeckung und jeder Abstand unter 0,10 mm. Meldet auch Texte mit line_spacing, den der Plot von KiCad 10.0.3 nicht beachtet. Exit 1 bei Fund."""
import os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gerber
from shapely import STRtree
CLI = r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"; B = sys.argv[1]; NAH = .15; GRENZE = .10
n = len(re.findall(r"\(line_spacing (?!1(?:\.0+)?\))", open(B, encoding="utf-8").read())); print("Texte mit eigenem Zeilenabstand:", n)
with tempfile.TemporaryDirectory() as d:
    r = subprocess.run([CLI, "pcb", "export", "gerbers", "-o", d + os.sep, "--layers", "F.SilkS,B.SilkS,F.Mask,B.Mask", "--no-protel-ext", B], capture_output=True, text=True)
    if r.returncode: raise SystemExit(r.stderr[-500:])
    D = {f.split("-")[-1][:-4]: os.path.join(d, f) for f in os.listdir(d) if f.endswith(".gbr")}
    for s in "FB":
        druck, stopp = gerber.lies(D[s + "_Silkscreen"]), gerber.lies(D[s + "_Mask"]); assert len(druck) > 50 and len(stopp) > 20, "Plot unvollstaendig"
        T = STRtree(stopp); fund = {}; nah = 0; kl = 9.
        for g in druck:
            for i in T.query(g.buffer(NAH)):
                a = g.distance(stopp[i]); kl = min(kl, a)
                if a == 0 and (v := g.intersection(stopp[i])).area > 1e-6: fund.setdefault(int(i), []).append(v)
                elif a < NAH:
                    nah += 1
                    if a < GRENZE: c = stopp[i].centroid; n += 1; print(f"   {s}: Druck nur {a:.3f} mm neben der Oeffnung bei {c.x:.2f}/{c.y:.2f} mm")
        print(f"{s}: {len(druck)} Druckobjekte ({sum(g.area for g in druck):.1f} mm2), {len(stopp)} Oeffnungen ({sum(g.area for g in stopp):.1f} mm2), auf Oeffnungen {len(fund)}, kleinster Abstand {kl:.3f} mm, {nah} Objekte naeher als {NAH} mm")
        for i, v in fund.items():
            c = stopp[i].centroid; n += 1; print(f"   {s}: Druck auf der Oeffnung bei {c.x:.2f}/{c.y:.2f} mm, {sum(g.area for g in v):.4f} mm2")
sys.exit(1 if n else 0)
