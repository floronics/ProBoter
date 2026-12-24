"""Ein Blatt einzeln zeichnen und pruefen: try_sheet.py <modul> <funktion> [arg] <ausgabeordner>"""
import sys, os, importlib, shutil, spec
from schlib import Design
mod, fn, out = sys.argv[1], sys.argv[2], sys.argv[-1]; args = [int(a) if a.isdigit() else a for a in sys.argv[3:-1]]
os.makedirs(out, exist_ok=True); H = os.path.dirname(os.path.abspath(__file__)); shutil.copytree(os.path.join(H, "..", "libs"), os.path.join(out, "libs"), dirs_exist_ok=True)
for f in ("sym-lib-table", "fp-lib-table"): shutil.copy(os.path.join(H, "..", f), out)
d = Design(out, "t", title="Test", rev="A"); s = getattr(importlib.import_module(mod), fn)(d, *args)
d.write(force=True); refs = {x["ref"] for x in s.symbols if x["ref"]}
nets = {n: [p for p in ps if p[0] in refs] for n, ps in spec.NETS.items()}; nets = {n: p for n, p in nets.items() if p}
want = {r for r in spec.PARTS if spec.sheet_of(r) == s.filename.split(".")[0]}; print("fehlende Teile:", sorted(want - refs), "fremde:", sorted(refs - want))
d.verify(nets, [p for p in spec.NO_CONNECT if p[0] in refs]); d.check_text(); d.render(os.path.join(out, "r"))
