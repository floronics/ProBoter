"""Erzeugt libs/mux.kicad_sym, libs/mux.pretty und die Projekt-Bibliothekstabellen."""
import os, re, json, uuid
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SYS = "C:/Program Files/KiCad/10.0/share/kicad/symbols/"
def block(lib, name):
    t = open(SYS + lib + ".kicad_sym", encoding="utf-8").read()
    i = t.index('\n\t(symbol "%s"' % name); j = t.find('\n\t(symbol "', i + 5)
    return t, t[i:j if j > 0 else t.rindex(')')].rstrip()
t, gnd = block("power", "GND"); _, v5 = block("power", "+5V")
head = t[:t.index('\n\t(symbol "')]
out = []
for new, src, old in [("PGND", gnd, "GND"), ("GND24", gnd, "GND"), ("SHIELD_LAN", gnd, "GND"),
                      ("VCOIL", v5, "+5V"), ("+3V3A", v5, "+5V"), ("+5VA", v5, "+5V"), ("+5V_HEAD", v5, "+5V"),
                      ("+3V3_LAN", v5, "+5V"), ("+24V_IN", v5, "+5V"), ("+24V_F", v5, "+5V")]:
    out.append(re.sub(r'(["\'])' + re.escape(old) + r'(?=\1|\\"|_\d)', lambda m: m.group(1) + new, src))
EFF = '(effects (font (size 1.27 1.27))%s)'
def prop(k, v, x, y, hide=False, just=""):
    return '\n\t\t(property "%s" "%s" (at %g %g 0)%s %s)' % (k, v, x, y, " (hide yes)" if hide else "", EFF % just)
def ic(name, ref, desc, left, right, top=(), bottom=(), w=15.24, fp="", ds=""):
    """Pins: (nummer, name, typ) oder None als Luecke; 2.54-mm-Raster."""
    n = max(len(left), len(right)); h = (n + 1) * 2.54
    if n % 2 == 0: h = (n + 2) * 2.54 if (n + 1) % 2 else h
    y0 = round((n - 1) / 2) * 2.54; hy = y0 + 2.54; lo = -(n - 1 - round((n - 1) / 2)) * 2.54 - 2.54
    x = w / 2; s = '\n\t(symbol "%s" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)' % name
    s += prop("Reference", ref, -x, hy + 1.27, just=" (justify left)") + prop("Value", name, -x, lo - 1.27 - 0, just=" (justify left)")
    s += prop("Footprint", fp, 0, 0, True) + prop("Datasheet", ds, 0, 0, True) + prop("Description", desc, 0, 0, True)
    s += '\n\t\t(symbol "%s_0_1" (rectangle (start %g %g) (end %g %g) (stroke (width 0.254) (type default)) (fill (type background))))' % (name, -x, hy, x, lo)
    s += '\n\t\t(symbol "%s_1_1"' % name
    def pin(p, px, py, a):
        return '\n\t\t\t(pin %s line (at %g %g %g) (length 5.08) (name "%s" %s) (number "%s" %s))' % (p[2], px, py, a, p[1], EFF % "", p[0], EFF % "")
    for lst, px, a in ((left, -x - 5.08, 0), (right, x + 5.08, 180)):
        for i, p in enumerate(lst):
            if p: s += pin(p, px, y0 - i * 2.54, a)
    for lst, py, a in ((top, hy + 5.08, 270), (bottom, lo - 5.08, 90)):
        k = len(lst)
        for i, p in enumerate(lst):
            if p: s += pin(p, (i - (k - 1) // 2) * 2.54, py, a)
    out.append(s + '\n\t\t)\n\t)')
I, O, B, PI, PO, PA, NC, OC = "input", "output", "bidirectional", "power_in", "power_out", "passive", "no_connect", "open_collector"
ic("TPIC6B595DWR", "U", "8-Bit-Schieberegister mit Low-Side-Ausgaengen 150 mA, 50-V-Klemmung",
   [("3", "SER IN", I), ("13", "SRCK", I), ("8", "~{SRCLR}", I), ("12", "RCK", I), ("9", "~{G}", I), None, None, ("18", "SER OUT", O)],
   [("4", "DRAIN0", OC), ("5", "DRAIN1", OC), ("6", "DRAIN2", OC), ("7", "DRAIN3", OC), ("14", "DRAIN4", OC), ("15", "DRAIN5", OC), ("16", "DRAIN6", OC), ("17", "DRAIN7", OC)],
   top=[("2", "VCC", PI)], bottom=[("10", "GND", PI), ("11", "GND", PI), ("19", "GND", PI), ("1", "NC", NC), ("20", "NC", NC)], w=20.32,
   fp="Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm", ds="https://www.ti.com/lit/gpn/tpic6b595")
ic("URB2405YMD-20WR3", "U", "Isolierter Wandler 9-36 V auf 5 V/4 A, 1,5 kV",
   [("1", "+VIN", PI), None, ("3", "CTRL", PA), None, ("2", "-VIN", PI)], [("6", "+VO", PO), None, ("5", "TRIM", PA), None, ("4", "0V", PA)],
   w=20.32, fp="mux:Converter_DEXU_URB24xxYMD-20WR3_THT")
ic("B0512S-1WR3", "U", "Isolierter Wandler 5 V auf 12 V, 1 W, 1,5 kV",
   [("2", "+VIN", PI), None, ("1", "-VIN", PI)], [("4", "+VO", PO), None, ("3", "0V", PA)], w=15.24, fp="mux:Converter_EVISUN_BxxxxS-1WR3_THT")
L = ["GP0", "GP1", "GND", "GP2", "GP3", "GP4", "GP5", "GND", "GP6", "GP7", "GP8", "GP9", "GND", "GP10", "GP11", "GP12", "GP13", "GND", "GP14", "GP15"]
R = ["GP16", "GP17", "GND", "GP18", "GP19", "GP20", "GP21", "GND", "GP22", "RUN", "GP26", "GP27", "AGND", "GP28", "ADC_VREF", "3V3_OUT", "3V3_EN", "GND", "VSYS", "VBUS"]
typ = lambda n: PI if n in ("GND", "AGND") else PO if n == "3V3_OUT" else PI if n == "VSYS" else PA if n in ("ADC_VREF", "3V3_EN", "VBUS", "RUN") else B
ic("PICO2_SOCKET_L", "J", "Buchsenleiste 1x20 fuer Raspberry Pi Pico 2 H, Pico-Pins 1 bis 20", [], [(str(i + 1), n, typ(n)) for i, n in enumerate(L)], w=15.24, fp="mux:PinSocket_1x20_Pico")
ic("PICO2_SOCKET_R", "J", "Buchsenleiste 1x20 fuer Raspberry Pi Pico 2 H, Pico-Pins 21 bis 40 (Pin 1 = Pico-Pin 21)", [(str(i + 1), n, typ(n)) for i, n in enumerate(R)], [], w=15.24, fp="mux:PinSocket_1x20_Pico")
open(ROOT + "/libs/mux.kicad_sym", "w", encoding="utf-8", newline="\n").write(head + "".join(out) + "\n)\n")

def fpt(name, desc, body):
    open(ROOT + "/libs/mux.pretty/%s.kicad_mod" % name, "w", encoding="utf-8", newline="\n").write(
        '(footprint "%s"\n\t(version 20260206)\n\t(generator "mux_make_libs")\n\t(layer "F.Cu")\n\t(descr "%s")\n' % (name, desc) + body + ")\n")
def txt(k, v, x, y, l): return '\t(property "%s" "%s" (at %g %g 0) (layer "%s") (effects (font (size 1 1) (thickness 0.15))))\n' % (k, v, x, y, l)
def rect(x1, y1, x2, y2, l, w): return '\t(fp_rect (start %g %g) (end %g %g) (stroke (width %g) (type solid)) (fill no) (layer "%s"))\n' % (x1, y1, x2, y2, w, l)
def pad(n, x, y, d, dr, sh="circle"): return '\t(pad "%s" thru_hole %s (at %g %g) (size %g %g) (drill %g) (layers "*.Cu" "*.Mask"))\n' % (n, sh, x, y, d, d, dr)
# DEXU, Draufsicht: gespiegelte Unteransicht aus dem Datenblatt S. 8 (Raster 2,54 mm, Loch 1,3 mm)
P = [("1", -10.16, 2.54), ("2", -10.16, -2.54), ("3", -10.16, -10.16), ("4", 10.16, -10.16), ("5", 10.16, 0), ("6", 10.16, 10.16)]
fpt("Converter_DEXU_URB24xxYMD-20WR3_THT", "DEXU URB24xxYMD-20WR3, 25.4x25.4x13.2 mm, Datenblatt REV A0-2023.02 S. 8", "\t(attr through_hole)\n" +
    txt("Reference", "REF**", 0, -14.2, "F.SilkS") + txt("Value", "URB2405YMD-20WR3", 0, 14.4, "F.Fab") +
    rect(-12.85, -12.85, 12.85, 12.85, "F.SilkS", .12) + rect(-12.7, -12.7, 12.7, 12.7, "F.Fab", .1) + rect(-13.2, -13.2, 13.2, 13.2, "F.CrtYd", .05) +
    "".join(pad(n, x, y, 2.2, 1.3, "rect" if n == "1" else "circle") for n, x, y in P))
# EVISUN B0512S-1WR3, Datenblatt V1.0 S. 4: Loch 1,0 mm, Raster 2,54 mm, Pinreihe 0,9 mm hinter der bedruckten Seite. Pin 1 oben, Gehaeuse nach rechts
fpt("Converter_EVISUN_BxxxxS-1WR3_THT", "EVISUN BxxxxS-1WR3, 11.68x6.0x10.2 mm, Datenblatt V1.0 S. 4, Loch 1,0 mm", "\t(attr through_hole)\n" +
    txt("Reference", "REF**", 2.1, -3.2, "F.SilkS") + txt("Value", "B0512S-1WR3", 2.1, 10.9, "F.Fab") +
    rect(-1.15, -2.17, 5.23, 9.79, "F.SilkS", .12) + rect(-.9, -2.03, 5.1, 9.65, "F.Fab", .1) + rect(-1.41, -2.29, 5.36, 9.91, "F.CrtYd", .05) +
    '\t(fp_line (start -1.39 -2.41) (end -1.39 -1.2) (stroke (width 0.12) (type solid)) (layer "F.SilkS"))\n\t(fp_line (start -1.39 -2.41) (end -0.2 -2.41) (stroke (width 0.12) (type solid)) (layer "F.SilkS"))\n' +
    "".join('\t(pad "%d" thru_hole %s (at 0 %g) (size 1.7 2) (drill 1) (layers "*.Cu" "*.Mask"))\n' % (i + 1, "rect" if i == 0 else "oval", 2.54 * i) for i in range(4)) +
    '\t(model "${KICAD10_3DMODEL_DIR}/Converter_DCDC.3dshapes/Converter_DCDC_Murata_CRE1xxxxxxSC_THT.step" (offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n')
k = open("C:/Program Files/KiCad/10.0/share/kicad/footprints/Connector_PinSocket_2.54mm.pretty/PinSocket_1x20_P2.54mm_Vertical.kicad_mod", encoding="utf-8").read()
open(ROOT + "/libs/mux.pretty/PinSocket_1x20_Pico.kicad_mod", "w", encoding="utf-8", newline="\n").write(k.replace("PinSocket_1x20_P2.54mm_Vertical", "PinSocket_1x20_Pico"))
open(ROOT + "/sym-lib-table", "w", newline="\n").write('(sym_lib_table\n  (version 7)\n  (lib (name "mux")(type "KiCad")(uri "${KIPRJMOD}/libs/mux.kicad_sym")(options "")(descr "Projektbibliothek mux-v2"))\n)\n')
open(ROOT + "/fp-lib-table", "w", newline="\n").write('(fp_lib_table\n  (version 7)\n  (lib (name "mux")(type "KiCad")(uri "${KIPRJMOD}/libs/mux.pretty")(options "")(descr "Projektbibliothek mux-v2"))\n)\n')
print("libs ok", len(out), "Symbole")
