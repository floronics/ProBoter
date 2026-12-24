"""Schreibt die Netzrollen (highspeed, signal, power, ground) mit den Platinennamen in .kicad-techtree.json."""
import sys, json, re, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pcbnew, spec, board
b = pcbnew.LoadBoard(sys.argv[1]); P = {(f.GetReference(), p.GetNumber()): p.GetNetname() for f in b.GetFootprints() for p in f.Pads()}
R = {"ground": r"GND|PGND|GND24|SHIELD_LAN", "highspeed": board.RF + r"|LAN_(TX|RX|RXC)_[NP]|LAN_X[IO]", "power": r"\+.*|VCOIL|VSYS|V24_.*|P[AB]_(IN|F|SW|S|M|OUT|12V)|LD_(IN|F|OUT)|GEN_C[PN]|LAN_1V2|DIG\d|DIG\d_L"}
o = {"highspeed": [], "power": [], "ground": [], "signal": []}
for n, ps in spec.NETS.items():
    r = next((k for k, e in R.items() if re.fullmatch(e, n)), "signal"); o[r].append(P[ps[0]])
c = json.load(open(sys.argv[2], encoding="utf-8")); c["layout"]["net_roles"] = {k: sorted(set(v)) for k, v in o.items()}
json.dump(c, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); print({k: len(v) for k, v in o.items()})
