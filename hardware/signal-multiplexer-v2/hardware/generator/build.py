"""Erzeugt den kompletten Schaltplan mux-v2 mit Hauptblatt, prueft Netzliste, ERC und Texte. build.py [zielordner] [--nur-pruefen]"""
import sys, os, shutil, spec
from schlib import Design
from dh import *
import sheets_probe, sheets_instr, sheets_power, sheets_ctrl
H = os.path.dirname(os.path.abspath(__file__)); a = [x for x in sys.argv[1:] if not x.startswith("--")]; out = os.path.abspath(a[0]) if a else os.path.dirname(H)
def build(out):
    if out != os.path.dirname(H):
        os.makedirs(out, exist_ok=True); shutil.copytree(os.path.join(H, "..", "libs"), os.path.join(out, "libs"), dirs_exist_ok=True)
        for f in ("sym-lib-table", "fp-lib-table"): shutil.copy(os.path.join(H, "..", f), out)
    pro = os.path.join(out, "mux-v2.kicad_pro")
    if not os.path.exists(pro): open(pro, "w", newline="\n").write('{\n  "meta": {\n    "filename": "mux-v2.kicad_pro",\n    "version": 3\n  }\n}\n')
    d = Design(out, "mux-v2", title="ProBoter Signal-Multiplexer v2", rev="A", company="ProBoter"); root = d.root_sheet(title="ProBoter Signal-Multiplexer v2", paper="A1", comment="Übersicht: Funktionsblöcke und Schnittstellen")
    sh = {}
    for n in range(1, 5): sh[f"probe{n}"] = sheets_probe.probe(d, n)
    sh["instr"] = sheets_instr.instr(d); sh["powerA"] = sheets_power.power(d, 6, "A"); sh["powerB"] = sheets_power.power(d, 7, "B"); sh["load"] = sheets_power.load(d)
    sh["supply"] = sheets_ctrl.supply(d); sh["control"] = sheets_ctrl.control(d); sh["driver"] = sheets_ctrl.driver(d); sh["lan"] = sheets_ctrl.lan(d)
    # ---- Hauptblatt: Spalten links Quellen/Leistung, Mitte Pruefspitzen, rechts Steuerung
    pos = {"probe1": (0, 0), "probe2": (0, 1), "probe3": (0, 2), "probe4": (0, 3), "instr": (1, 0), "driver": (2, 0), "control": (3, 0), "lan": (3, 1), "supply": (3, 2), "powerA": (4, 0), "powerB": (4, 1), "load": (4, 2)}
    right = {"probe": lambda n: not n.startswith("DRV_"), "instr": lambda n: not (n.startswith("DRV_") or n.startswith("SC") or n in ("GEN_BUS", "SENSE_HI", "SENSE_LO", "DMM_HI_P", "DMM_LO_P")), "driver": lambda n: n.startswith("DRV_") or n.startswith("HEAD"), "control": lambda n: n.startswith("LAN") or n in ("SER5", "SRCK5", "RCK5", "G_N", "SER_OUT", "BYP_EN_A", "BYP_EN_B", "VTEST_SEL") or n.endswith("_SEL"),
             "lan": lambda n: False, "supply": lambda n: False, "power": lambda n: not n.startswith("DRV_") and not n.startswith("BYP"), "load": lambda n: False}
    sh_nets = spec.shared(); X0, W, GX = 63.5, 50.8, 142.24; ytop = {c: 50.8 for c in range(5)}
    for key, (c, r) in sorted(pos.items(), key=lambda kv: kv[1]):
        names = [n for n, s in sh_nets.items() if key in s]; f = right[key.rstrip("1234AB") if key[:5] in ("probe", "power") else key]
        nat = lambda n: [int(t) if t.isdigit() else t for t in __import__("re").split(r"(\d+)", n)]
        lt, rt = sorted([n for n in names if not f(n)], key=nat), sorted([n for n in names if f(n)], key=nat)
        x = X0 + GX * c; y = ytop[c]; h = max(len(lt), len(rt), 3) * 2.54 + 5.08
        pins = [(n, "left", y + 5.08 + 2.54 * i) for i, n in enumerate(lt)] + [(n, "right", y + 5.08 + 2.54 * i) for i, n in enumerate(rt)]
        d.link(sh[key], x, y, W, h, pins)
        for n, side, py in pins:
            if side == "left": root.wire((x, py), (x - 5.08, py)); root.label(n, x - 5.08, py, angle=180)
            else: root.wire((x + W, py), (x + W + 5.08, py)); root.label(n, x + W + 5.08, py)
        ytop[c] = y + h + 20.32
    root.note("SIGNAL-MULTIPLEXER v2 FÜR DEN PROBOTER\n"
              "Vier Prüfspitzen auf Oszilloskop, Multimeter, Generator und Durchgangstest, zwei Leistungspfade und ein Lastpfad für den Prüfling.\n"
              "Massen: GND (Signal, Logik), PGND (Leistung, über 10 kOhm an GND), GND24 (24-V-Eingang, isoliert), SHIELD_LAN (Schirm der Netzwerkbuchse).\n"
              "Alle Eingänge und Ausgänge: höchstens 30 V. Anforderungen (E1 bis S10): konzept.md. Abweichungen (A1 bis A10): README.md.\n"
              "Dieser Schaltplan wird aus generator/build.py erzeugt. Änderungen gehören in generator/, nicht in die Blätter.", X0 - 25.4, max(ytop.values()) + 10.16, 1.27)
    return d
if __name__ == "__main__":
    d = build(out); d.write(force="--force" in sys.argv)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda f: f(), (lambda: d.verify(spec.NETS, spec.NO_CONNECT), d.erc, d.check_text)))
