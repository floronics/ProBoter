"""Routing-Plan: Breitenklassen, Reihenfolge, erlaubte Lagen und Flaechen je Stufe. Masken: 1 = F.Cu, 2 = In2.Cu, 4 = B.Cu."""
import re, math, spec, board
# Klasse: (Breite, Abstand)
WIDTHS = {"RF": (0.33, 0.2), "ETH": (0.21, 0.15), "SIG": (0.2, 0.15), "COIL": (0.25, 0.15), "SUP": (0.4, 0.15), "FINE": (0.25, 0.15), "AUX": (0.25, 0.25), "PG": (0.4, 0.25), "GEN": (0.5, 0.2), "SH": (0.4, 0.3), "DMM": (1.0, 0.2), "SENSE": (0.3, 0.2), "PWR": (0.8, 0.25), "V24": (1.5, 1.5)}
def width(n):
    c = board.cls(n)
    if n in ("+3V3_LAN", "+3V3", "GND", "LAN_1V2", "+3V3A"): return "FINE"
    if n.startswith("GEN_"): return "GEN"
    if n == "SHIELD_LAN": return "SH"
    if c == "DMM": return "DMM" if re.fullmatch(r"DMM_.*|P\d_[DE]|LOGND", n) else "SENSE"
    return {"RF50": "RF", "ETH100": "ETH", "V24": "V24", "COIL": "COIL", "LEISTUNG": "PWR", "VERSORGUNG": "SUP"}.get(c, "SIG")
PLANES = {"GND", "PGND", "VCOIL", "+5V"}
SCRIPT = {"GND24", "V24_FU", "V24_D", "+24V_IN", "+24V_F"}                    # von Hand gelegt (power.py)
HAND = {"LAN_1V2"}   # Leitung in highspeed.py, nur der Testpunkt kommt aus dem Router
INSEL = r"P[AB]_.*|DRV_K[678]0.|DRV_SW.|LD_.*"                                  # duerfen In2 nutzen (dort liegt keine VCOIL-Flaeche)
def reroute(n): return n in PLANES
def stage(s):
    s = str(s); TPN = {n for n, ps in spec.NETS.items() if any(r.startswith("TP") for r, _ in ps)}; tp = s == "TP"; nur = set(s[2:].split(",")) if s.startswith("R:") else None; s = "2" if tp or nur else s
    def f(n):
        w = width(n)
        if tp and n not in TPN or nur and n not in nur: return None
        if s == "RF": return ("RF", 1, 0, 0) if w == "RF" else None
        if n in SCRIPT or (n in HAND and not tp and not nur): return None
        if board.cls(n) == "LEISTUNG" and n != "PGND": return ("AUX", 7, 0, 3)
        if s == "1": return ("RF", 1, 0, 0) if w == "RF" else None
        if n in PLANES: return (w if n == "GND" else "PG" if n == "PGND" else "SUP", 7 if n == "VCOIL" else 5, 1, 1 if n in ("GND", "PGND") else 2)
        if w == "RF": return ("RF", 1, 0, 0)
        if w == "ETH": return ("ETH", 5, 0, 0)
        if s == "2F": return (w, 7 if re.fullmatch(INSEL, n) else 5, 0, {"DMM": 1, "SENSE": 2, "GEN": 1, "SUP": 2}.get(w, 3))
        return (w, 7 if w in ("SIG", "COIL") or re.fullmatch(INSEL, n) else 5, 0, {"DMM": 1, "SENSE": 2, "GEN": 1, "SUP": 2}.get(w, 3))
    return f
def zones(s):
    # Arten: 0 = reserviert fuer ein Netz, 1 = gesperrt, 2 = Ebene (Maske 8 = In1, 2 = In2), 3 = keine Vias
    import power
    Z = [(2, n, {"1": 8, "3": 2}[l], shrink(p)) for n, l, p in power.GND if l in "13" and n != "GND24"]
    for n in power.RESV:
        for ls, p in power.P[n]:
            if ls != "V": Z.append((0, n, {"FB": 5, "F": 1, "B": 4}[ls], p))
    Z += [(5, n, 2, p) for n, l, p in power.GND if l == "3"]                  # In2: Versorgungsflaechen moeglichst nicht zerschneiden
    Z.append((6, "VCOIL", 2, [(127.2, 58.0), (138.6, 58.0), (138.6, 139.2), (127.2, 139.2)]))   # einzige Zuleitung der Spulenversorgung bleibt frei
    x, y, r = power.H3R; Z.append((1, None, 5, [(x + r * math.cos(i * math.pi / 12), y + r * math.sin(i * math.pi / 12)) for i in range(24)]))
    Z.append((7, None, 7, [(0.6, 67.5), (98, 67.5), (98, 84), (126.5, 84), (126.5, 139.4), (123.5, 139.4), (123.5, 87), (95, 87), (95, 70.5), (0.6, 70.5)]))   # Spalt PGND/GND
    Z.append((4, None, 7, [(0, 67.5), (98, 67.5), (98, 84), (126.5, 84), (126.5, 140), (0, 140)]))
    return Z + [(1, None, 7, [(159.9, 104.6), (188.6, 104.6), (188.6, 139.9), (159.9, 139.9)]), (1, None, 7, [(148.9, 103.2), (157.0, 103.2), (157.0, 128.4), (148.9, 128.4)])]
def shrink(p, d=0.45):
    """Achsparalleles Polygon nach innen versetzen, damit Vias ganz in der Flaeche liegen"""
    import power
    o = []
    for x, y in p: o.append(next((a, b) for a, b in ((x + d, y + d), (x - d, y + d), (x + d, y - d), (x - d, y - d)) if sum(power.inside(a + e, b + f, p, d * .9) for e, f in ((0, 0),)) or False) if any(power.inside(x + e * d, y + f * d, p, d * .9) for e in (-1, 1) for f in (-1, 1)) else (x, y))
    return o
