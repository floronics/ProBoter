"""Kandidatenpaket samt Plan aus einer gefuellten Platine: kandidat.py <gefuellte platine> <ordner> <schritt> <gruende.json> <note>   (KRT-Python)
gruende.json: {"REF": "Grund"} fuer jedes bewegte, neue oder entfernte Bauteil. Gewollt geaenderte Flaeche eines Netzes ohne neue Leitung: {"zone:NETZ": "Grund"}. Fehlt ein Grund oder aendert sich der Umriss einer fremden Flaeche, bricht das Skript ab."""
import sys, os, json, hashlib, shutil
sys.path.insert(0, "C:/Users/luisk/Documents/GitHub/kicad-design-techtree/skills/kicad-design-techtree/scripts")
from layoutlib.compare import compare
neu, N, schritt, gr, note = sys.argv[1:6]; gr = json.load(open(gr, encoding="utf-8")); zg = {k[5:]: gr.pop(k) for k in list(gr) if k.startswith("zone:")}; os.makedirs(N, exist_ok=True)
for e in ("pcb", "pro", "dru"): shutil.copyfile(neu[:-3] + e, f"{N}/mux-v2.kicad_{e}")
d = compare("mux-v2.kicad_pcb", neu, limit=10 ** 9); S = ("examples_a", "examples_b")
nets = sorted({r[0] for k in ("tracks", "vias") for s in S for r in d[k][s]} | set(zg)); weg = [r for k in ("tracks", "vias") for r in d[k]["examples_a"]]; refs = {r[0] for s in S for r in d["footprints"][s]}
assert refs == set(gr), ("Bauteile ohne Grund oder Grund ohne Aenderung", refs ^ set(gr)); Z = d["zones"]["examples"]; fremd = [z for z in Z if z["zone"][0] not in nets]
schlecht = [z for z in fremd if z.get("outline_diff_mm2") != 0]; assert not schlecht, schlecht
json.dump(dict(source_sha256=hashlib.sha256(open("mux-v2.kicad_pcb", "rb").read()).hexdigest(), step=schritt, nets=nets, pose_changes=[dict(ref=r, reason=g) for r, g in gr.items()],
    adjustments=[dict(net=r[0], reason="siehe note") for r in weg], zones=[dict(net=a, name=b) for a, b in sorted({(z["zone"][0], z["zone"][2]) for z in Z if z["zone"][0] in nets})],
    refilled_foreign_zones=[dict(name=z["zone"][2], fill_diff_mm2=z.get("fill_diff_mm2")) for z in fremd], note=note + "".join(f" Flaeche {k}: {g}." for k, g in zg.items())), open(f"{N}/mux-v2.plan.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(nets), "Netze,", len(weg), "entfernt,", len(refs), "Bauteile,", len(fremd), "fremde Flaechen neu gefuellt")
