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
