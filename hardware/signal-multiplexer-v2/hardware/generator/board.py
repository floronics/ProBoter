"""Baut die platzierte Platine aus Schaltplan und poses.json: Umriss, Lagenaufbau, Netzklassen, Regeln, Gruppen, Bestueckungsdruck.
Aufruf (KiCad-Python): board.py <zielordner mit Schaltplan> <poses.json>"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spec
try: import pcbnew, pcblib; FMM = pcbnew.FromMM
except ImportError: pcbnew = None   # plan.py braucht nur die Netzklassen
W, H, OX, OY = 200, 140, 40, 30
FELD = (185.5, 111.5, 194.5, 122.5)   # Seriennummernfeld JLCPCB 8 x 8 mm mit 0,5 mm Rand und 2 mm Streifen fuer die Nummer, keine Vias
RF, RFW = r"PROBE\d|P\d_[ABC]|SC\d(_K|_T)?", 0.33
CLS = [("RF50", RF), ("ETH100", r"LAN_(TX|RX|RXC)_[NP]"), ("DMM", r"DMM_.*|P\d_[DE]|LOGND|IQ_.*|IQ[AB]_.*|SENSE_.*"), ("V24", r"\+24V_.*|V24_.*|GND24"), ("COIL", r"DRV_.*|HEAD\d_SW|P[AB]_(BK|BKZ|L\d)|LD_L\d"),
       ("LEISTUNG", r"P[AB]_(IN|F|SW|S|M|OUT)|LD_(IN|F|OUT)|PGND"), ("VERSORGUNG", r"\+5V|\+5V_HEAD|VCOIL|\+3V3|\+3V3A|\+5VA|\+3V3_LAN|GND|SHIELD_LAN|GEN_.*|VSYS")]
CLASSES = {"RF50": dict(track_width=RFW, clearance=0.2), "ETH100": dict(track_width=0.21, clearance=0.15, diff_pair_width=0.21, diff_pair_gap=0.15),
           "DMM": dict(track_width=0.5, clearance=0.2), "V24": dict(track_width=1.5, clearance=0.3, via_diameter=0.8, via_drill=0.4), "COIL": dict(track_width=0.25, clearance=0.15),
           "LEISTUNG": dict(track_width=2.0, clearance=0.25, via_diameter=0.8, via_drill=0.4), "VERSORGUNG": dict(track_width=0.4, clearance=0.15)}
RULES = {"min_clearance": 0.15, "min_track_width": 0.15, "min_via_diameter": 0.45, "min_through_hole_diameter": 0.2, "min_via_annular_width": 0.1, "min_hole_clearance": 0.25, "min_hole_to_hole": 0.25, "min_copper_edge_clearance": 0.3,
         "min_text_height": 0.8, "min_text_thickness": 0.12, "min_silk_clearance": 0.1, "solder_mask_to_copper_clearance": 0.0, "min_resolved_spokes": 1}
DRU = '''(version 1)
# Isolierte 24-V-Seite: 3 mm zu allen anderen Netzen. Am Kondensator C905 ueber der Trennstelle gilt sein Padabstand von 1,8 mm.
(rule "Trennstelle 24 V" (condition "A.NetClass == 'V24' && B.NetClass != 'V24'") (constraint clearance (min 3mm)))
(rule "Trennstelle 24 V an C905" (condition "A.NetClass == 'V24' && B.NetClass != 'V24' && (A.memberOfFootprint('C905') || B.memberOfFootprint('C905'))") (constraint clearance (min 1.75mm)))
# Leistungsmasse PGND: 3 mm zu GND. Ausnahmen: die gewollte Verbindung JP801/R802 und das Pad der Schraubbohrung H3 neben D601.
(rule "PGND zu GND" (condition "A.NetName == 'PGND' && B.NetName == 'GND'") (constraint clearance (min 3mm)))
(rule "PGND zu GND an JP801 und R802" (condition "A.NetName == 'PGND' && B.NetName == 'GND' && (A.memberOfFootprint('JP801') || B.memberOfFootprint('JP801') || A.memberOfFootprint('R802') || B.memberOfFootprint('R802'))") (constraint clearance (min 0.3mm)))
(rule "PGND zu GND an JP801 und R802, Leitungen" (condition "A.NetName == 'PGND' && B.NetName == 'GND' && A.Type != 'Zone' && B.Type != 'Zone' && A.intersectsArea('PGND-Verbindung') && B.intersectsArea('PGND-Verbindung')") (constraint clearance (min 0.3mm)))
(rule "PGND zu GND an H3" (condition "A.NetName == 'PGND' && B.NetName == 'GND' && (A.memberOfFootprint('H3') || B.memberOfFootprint('H3'))") (constraint clearance (min 1.75mm)))
# Lastpfad DUT OUT und LAST: ebenfalls 3 mm zu GND (L4).
(rule "Lastpfad zu GND" (condition "(A.NetName == '/Lastpfad/LD_IN' || A.NetName == '/Lastpfad/LD_F' || A.NetName == '/Lastpfad/LD_OUT') && B.NetName == 'GND'") (constraint clearance (min 3mm)))
# Schirm der LAN-Buchse: 1,5 mm zu allen anderen Netzen, damit S7 nicht am Loetstopplack haengt. Ausnahme: das Leitungspaar zwischen den Stiften der Buchse.
(rule "Schirm LAN" (condition "A.NetName == 'SHIELD_LAN' && B.NetName != 'SHIELD_LAN' && !B.memberOfFootprint('J1201')") (constraint clearance (min 1.5mm)))
(rule "Schirm LAN am Leitungspaar" (condition "A.NetName == 'SHIELD_LAN' && B.NetClass == 'ETH100'") (constraint clearance (min 0.4mm)))
# Drain-Kuehlflaechen der BSP149 halten Abstand zu den 50-Ohm-Leitungen, damit die Leitungsimpedanz gleich bleibt.
(rule "Kuehlflaeche zu 50 Ohm" (condition "A.Type == 'Zone' && A.Name == 'KUEHL*' && B.NetClass == 'RF50'") (constraint clearance (min 0.8mm)))
'''
def cls(n):
    for c, p in CLS:
        if re.fullmatch(p, n): return c
def text(b, s, x, y, size=1.0, layer=pcbnew and pcbnew.F_SilkS, just=0, rot=0, bold=False):
    t = pcbnew.PCB_TEXT(b.board); t.SetText(s); t.SetPosition(b.pt(x, y)); t.SetLayer(layer); t.SetTextSize(pcbnew.VECTOR2I(FMM(size), FMM(size))); t.SetTextThickness(FMM(max(.15, size * (.2 if bold else .15))))
    t.SetHorizJustify([pcbnew.GR_TEXT_H_ALIGN_CENTER, pcbnew.GR_TEXT_H_ALIGN_LEFT, pcbnew.GR_TEXT_H_ALIGN_RIGHT][just]); t.SetTextAngleDegrees(rot)
    if layer == pcbnew.B_SilkS: t.SetMirrored(True)
    b.board.Add(t); return t
def netmap(b):
    """Spezifikationsname -> Netzname auf der Platine (unbenannte Netze heissen im Schaltplan Net-(...))"""
    P = {(f.GetReference(), p.GetNumber()): p.GetNetname() for f in b.board.GetFootprints() for p in f.Pads()}
    return {n: P[ps[0]] for n, ps in spec.NETS.items()}
def build(d, poses):
    pf = d + "/mux-v2.kicad_pcb"
    if os.path.exists(pf): os.remove(pf)
    if os.path.exists(d + "/.pcbgen-refs.json"): os.remove(d + "/.pcbgen-refs.json")
    pcblib.create_board(d, "mux-v2", layers=4); b = pcblib.Board(d, "mux-v2", size=(W, H), origin=(OX, OY)); sys.stdout = open(os.devnull, "w"); b.sync_footprints(prune=True); b.link_schematic(); sys.stdout = sys.__stdout__
    tp = sorted([r for r in b.fps if r.startswith("TP")], key=lambda r: int(r[2:]))
    for r, f in b.fps.items():
        if r in poses: b.place(r, *poses[r][:3])
        elif r in tp: b.place(r, 5 + 4 * (tp.index(r) % 40), 155, 0, "bottom")
        else: raise SystemExit("ohne Pose: " + r)
    b.outline(radius=3.0)
    m = netmap(b); names = {}
    for n in spec.NETS: names.setdefault(cls(n), []).append(m[n])
    pats = [(c, n) for c in CLASSES for n in names.get(c, [])] + [("V24", p.GetNetname()) for p in b.fps["U901"].Pads() if p.GetNumber() == "3"]  # CTRL ist offen, liegt aber auf der 24-V-Seite
    pro = json.load(open(d + "/mux-v2.kicad_pro", encoding="utf-8")); ns = pro.setdefault("net_settings", {}); ns["classes"] = [dict(pcblib._NETCLASS_DEFAULT, clearance=0.15, track_width=0.2)] + [c for c in ns.get("classes", []) if c.get("name") != "Default"]; json.dump(pro, open(d + "/mux-v2.kicad_pro", "w", encoding="utf-8"), indent=2)
    b.set_netclasses(CLASSES, pats, rules=RULES, quiet=True); open(d + "/mux-v2.kicad_dru", "w", encoding="utf-8").write(DRU)
    pj = json.load(open(d + "/design-blocks.json", encoding="utf-8"))
    for g in pj["blocks"]:
        G = pcbnew.PCB_GROUP(b.board); G.SetName(g["id"]); b.board.Add(G)
        for r in g["refs"]: G.AddItem(b.fps[r])
    return b, m
if __name__ == "__main__":
    d = os.path.abspath(sys.argv[1]); poses = {k: tuple(v) for k, v in json.load(open(sys.argv[2])).items() if k != "SN"}
    b, m = build(d, poses); import silk; silk.draw(b, text)
    b.hide_crowded = True; b.tidy_references(size=0.8, thickness=0.13); b.board.SetFileName(d + "/mux-v2.kicad_pcb"); pcbnew.SaveBoard(d + "/mux-v2.kicad_pcb", b.board); b.set_stackup("JLC04161H-7628", inner=("signal", "signal"), quiet=True)
    print("geschrieben:", len(b.fps), "Footprints,", len(m), "Netze")
