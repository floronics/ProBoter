"""Footprint-Varianten fuer Steckverbinder an der Plattenkante: gleiche Pads und Hoefe wie in der KiCad-Bibliothek, nur der Bestueckungsdruck endet vor der Kante."""
import re, os, json
SRC = "C:/Program Files/KiCad/10.0/share/kicad/footprints/"; DST = "libs/mux.pretty/"
def lies(l, n): return open(f"{SRC}{l}.pretty/{n}.kicad_mod", encoding="utf-8").read()
def schreib(t, alt, neu, d):
    t = t.replace(f'(footprint "{alt}"', f'(footprint "{neu}"', 1); t = re.sub(r'\(property "Value" "[^"]*"', f'(property "Value" "{neu}"', t, count=1); t = re.sub(r'\(descr "([^"]*)"', lambda m: f'(descr "{m.group(1)}; {d}"', t, count=1)
    open(DST + neu + ".kicad_mod", "w", encoding="utf-8", newline="\n").write(t); print(neu, "Pads", len(re.findall(r"\(pad ", t)))
form = lambda t: re.finditer(r'\n\t\((fp_line|fp_poly)[\s\S]*?\n\t\)', t)
n = "AMASS_XT30PW-M_1x02_P2.50mm_Horizontal"; t = lies("Connector_AMASS", n)
for m in list(form(t)):
    s = m.group(0)
    if '"F.SilkS"' in s and "-13.21" in s: t = t.replace(s, "" if s.count("-13.21") == 2 else s.replace("-13.21", "-12.7"))
schreib(t, n, "AMASS_XT30PW-M_Kante", "Bestueckungsdruck endet 0,3 mm vor der Plattenkante")
for k in (2, 4):
    n = f"TerminalBlock_Phoenix_MKDS-1,5-{k}-5.08_1x0{k}_P5.08mm_Horizontal"; t = lies("TerminalBlock_Phoenix", n)
    for m in list(form(t)):
        s = m.group(0)
        if '"F.SilkS"' in s and "fp_poly" in s: t = t.replace(s, s.replace("0 4.72", "0 4.2").replace("5.33", "4.62"))
    schreib(t, n, f"Phoenix_MKDS-1,5-{k}-5.08_Kante", "Pin-1-Marke liegt innerhalb des Umrisses")
n = "AMASS_XT30UPB-F_1x02_P5.0mm_Vertical"; t = lies("Connector_AMASS", n)
for m in re.finditer(r'\n\t\(fp_text user "[+-]"[\s\S]*?\n\t\)', t):   # Polzeichen kleiner, damit sie nicht in die Klemme daneben ragen
    s = m.group(0)
    if '"F.SilkS"' in s: t = t.replace(s, re.sub(r"\(at -4 0", "(at -3.6 0", s).replace("(size 1.5 1.5)", "(size 1 1)") if '"-"' in s else s)
assert t.count("(drill 1.8)") == 2; t = t.replace("(drill 1.8)", "(drill 1.9)")   # Datenblatt XT30UPB-F S. 3: Loch 1,90 mm
schreib(t, n, "AMASS_XT30UPB-F_Schmal", "Minuszeichen kleiner und naeher am Umriss, Loch 1,9 mm nach Datenblatt")
n = "JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical"; t = lies("Connector_JST", n); assert t.count("(drill 0.95)") == 4; t = t.replace("(drill 0.95)", "(drill 1)")   # Datenblatt XH-nA: Loch 1,0 mm +0,1/-0, Pin 0,63 mm quadratisch
schreib(t, n, "XH-4A_1x04_P2.50mm_Vertical", "Loch 1,0 mm nach Datenblatt XH-4A")
n = "Relay_SPDT_Omron-G5LE-1"; t = lies("Relay_THT", n); assert t.count("(drill 1.3)") == 5; t = t.replace("(drill 1.3)", "(drill 1.4)")   # Datenblatt G5LE S. 2: 1,3 mm +0,2/-0; mit -0,08 mm von JLCPCB passt der Pin (Diagonale 1,26 mm) sonst nicht
schreib(t, n, "Relay_SPDT_Omron-G5LE-1_D1.4", "Loch 1,4 mm, Datenblatt 1,3 +0,2/-0")
n = "Relay_SPST_RAYEX-L90AS"; t = lies("Relay_THT", n); assert t.count("(drill 1.6)") == 2 and t.count("(size 3 3)") == 2; t = t.replace("(drill 1.6)", "(drill 2.1)").replace("(size 3 3)", "(size 4 4)")   # Datenblatt HF2150 S. 257: Kontakte 2,1 mm, Spule 1,1 mm; Lochbild gleich
schreib(t, n, "Relay_SPST_Hongfa-HF2150-1A", "Hongfa HF2150-1A, gleiches Lochbild, Kontaktloch 2,1 mm nach Datenblatt")
n = "AMASS_XT60PW-M_1x02_P7.20mm_Horizontal"; t = lies("Connector_AMASS", n)
for m in list(form(t)):
    s = m.group(0)
    if '"F.SilkS"' in s and "-16.46" in s: t = t.replace(s, "" if s.count("-16.46") == 2 else s.replace("-16.46", "-15.95"))
assert t.count("(drill 2.7)") == 2 and t.count("(drill oval 0.6 1.7)") == 2; t = t.replace("(drill 2.7)", "(drill 2.9)").replace("(drill oval 0.6 1.7)", "(drill oval 0.8 1.9)").replace("(size 0.9 2)", "(size 1.4 2.5)")   # Datenblatt XT60PW-M: 2 x 2,9 mm, Schlitze 0,8 x 1,9 mm
for a, b in (("(at -2.8 2.5 0)", "(at -3.4 -3.4 0)"), ("(at 9.5 2.5 0)", "(at 10.4 -3.4 0)")): assert a in t; t = t.replace(a, b)   # Polzeichen neben den Pads
schreib(t, n, "AMASS_XT60PW-M_Kante", "Loecher nach Datenblatt, Bestueckungsdruck endet 0,3 mm vor der Plattenkante")
n = "AMASS_XT60-F_1x02_P7.20mm_Vertical"; t = lies("Connector_AMASS", n); assert t.count("(drill 4.5)") == 2; t = t.replace("(drill 4.5)", "(drill 4.6)")   # Datenblatt XT60PB30-F S. 2: 4,6 mm
for s, x in (("-", 0), ("+", 7.2)): t = t.rstrip()[:-1] + f'\t(fp_text user "{s}"\n\t\t(at {x} 5.5 270)\n\t\t(layer "F.SilkS")\n\t\t(effects (font (size 1.5 1.5) (thickness 0.2)))\n\t)\n)\n'   # Polung: Pad 1 (abgeschraegte Seite) = Minus. 270 Grad: J802 steht mit 90 Grad auf der Platine, das Minus bleibt so waagrecht (F-44)
schreib(t, n, "AMASS_XT60PB-F_Vertical", "Loch 4,6 mm nach Datenblatt XT60PB30-F")
