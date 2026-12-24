"""Kleiner Gerber-Leser fuer die Plots von KiCad: lies(datei) -> Liste von Flaechen (shapely, mm, Platinenkoordinaten wie in den Dokumenten: x nach rechts, y nach unten, Ursprung linke obere Ecke).
Kennt Blenden C, R, O, die Makros RoundRect und FreePoly, Linien, Boegen, Flaechen (G36/G37) und Blitze (D03). Unbekanntes fuehrt zum Abbruch, damit nichts still fehlt."""
import math, re
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
def makro(name, koerper, a):
    if name == "RoundRect": return Polygon([(a[1], a[2]), (a[3], a[4]), (a[5], a[6]), (a[7], a[8])]).buffer(a[0], 16)
    z = [l for l in koerper.replace("\n", "").split("*") if l and not l.startswith("0 ")]
    if len(z) != 1 or not z[0].startswith("4,1,"): raise SystemExit(f"Gerber: Makro {name} unbekannt")
    w = z[0].split(",")[3:]; p = [float(v) for v in w[:-1]]; return affinity.rotate(Polygon(list(zip(p[0::2], p[1::2]))), a[0] if a else 0, origin=(0, 0)).buffer(0)
def lies(datei, x0=40.0, y0=30.0, ursprung=None):
    t = open(datei, encoding="utf-8", errors="replace").read(); M = {m[1]: m[2] for m in re.finditer(r"%AM(\w+)\*(.*?)%", t, re.S)}; t = re.sub(r"%AM\w+\*.*?%", "", t, flags=re.S); A = {}; out = []; fmt = 1e6; cur = None; x = y = 0.0; g36 = False; pts = []; modus = 1
    for z in t.split("\n"):
        z = z.strip()
        if z.startswith("%"):
            if m := re.match(r"%FSLAX\d(\d)Y", z): fmt = 10 ** int(m[1])
            elif m := re.match(r"%ADD(\d+)(\w+),?([^*]*)\*%", z):
                p = [float(v) for v in m[3].split("X") if v]; n = m[2]
                A[int(m[1])] = ("C", p[0]) if n == "C" else ("F", box(-p[0] / 2, -p[1] / 2, p[0] / 2, p[1] / 2)) if n == "R" else ("F", LineString([(-max(p[0] - p[1], 0) / 2, -max(p[1] - p[0], 0) / 2), (max(p[0] - p[1], 0) / 2, max(p[1] - p[0], 0) / 2)]).buffer(min(p[:2]) / 2, 16)) if n == "O" else ("F", makro(n, M[n], p))
            elif z.startswith("%LPC"): raise SystemExit("Gerber: abziehende Polaritaet, bitte ohne --subtract-soldermask plotten")
            elif not z.startswith(("%MOMM", "%LPD", "%TF.", "%TA.", "%TO.", "%TD")): raise SystemExit(f"Gerber: Befehl {z[:40]!r} unbekannt")
            continue
        for c in z.split("*"):
            if not c or c.startswith("G04") or c in ("G75", "M02", "G90"): continue
            if c in ("G01", "G02", "G03"): modus = int(c[2]); continue
            if c == "G36": g36 = True; pts = []; continue
            if c == "G37":
                g36 = False
                if len(pts) > 2: out.append(Polygon(pts).buffer(0))
                pts = []; continue
            if (m := re.match(r"D(\d+)$", c)) and int(m[1]) >= 10: cur = int(m[1]); continue
            m = re.match(r"(?:G0?([123]))?(?:X(-?\d+))?(?:Y(-?\d+))?(?:I(-?\d+))?(?:J(-?\d+))?D0?([123])$", c)
            if not m: raise SystemExit(f"Gerber: Befehl {c[:40]!r} unbekannt")
            if m[1]: modus = int(m[1])
            nx = int(m[2]) / fmt if m[2] else x; ny = int(m[3]) / fmt if m[3] else y; W = [(x, y), (nx, ny)]
            if m[6] == "1" and modus > 1:
                cx, cy = x + int(m[4] or 0) / fmt, y + int(m[5] or 0) / fmt; r = math.hypot(x - cx, y - cy); a = math.atan2(y - cy, x - cx); e = math.atan2(ny - cy, nx - cx); d = (e - a) % (2 * math.pi) if modus == 3 else -((a - e) % (2 * math.pi)); d = d or (2 * math.pi if modus == 3 else -2 * math.pi)
                n = max(8, int(abs(d) * 16)); W = [(cx + r * math.cos(a + d * i / n), cy + r * math.sin(a + d * i / n)) for i in range(n + 1)]
            if g36:
                if m[6] == "2":
                    if len(pts) > 2: out.append(Polygon(pts).buffer(0))
                    pts = [(nx, ny)]
                else: pts += W[1:]
            elif m[6] == "1":
                k, v = A[cur]
                if k != "C": raise SystemExit("Gerber: Linie mit nicht runder Blende")
                out.append((LineString(W) if W[0] != W[-1] or len(W) > 2 else Point(W[0])).buffer(v / 2, 8))
            elif m[6] == "3": k, v = A[cur]; out.append(Point(nx, ny).buffer(v / 2, 16) if k == "C" else affinity.translate(v, nx, ny))
            x, y = nx, ny
    return [affinity.affine_transform(g, (1, 0, 0, -1, -x0, -y0)) for g in out if not g.is_empty]
