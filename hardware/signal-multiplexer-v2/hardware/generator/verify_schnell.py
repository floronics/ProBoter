"""verify_candidate.py des Techtrees mit denselben Pruefungen, aber die beiden KRT-Einzelpruefungen je Netz (Stummel, Schleifen) laufen in einem Prozess und laden die Platine nur einmal.
Aufruf wie verify_candidate.py, mit dem KRT-Python."""
import contextlib, importlib, io, os, sys
K = "C:/Users/luisk/Documents/GitHub/kicad-design-techtree/skills/kicad-design-techtree/scripts"; sys.path.insert(0, K)
import verify_candidate as v
R = os.path.abspath("tools/KiCadRoutingTools"); sys.path[1:1] = [R + "/py_tools", R + "/py_router"]; alt = v.run; MOD = {}
def lade(name):
    if name not in MOD:
        m = MOD[name] = importlib.import_module(name); import kicad_parser
        if not hasattr(kicad_parser, "_merk"):
            f = kicad_parser.parse_kicad_pcb; C = kicad_parser._merk = {}
            def g(p, *a, **k):
                s = (str(p), os.path.getmtime(p), a, tuple(sorted(k.items())))
                if s not in C: C[s] = f(p, *a, **k)
                return C[s]
            kicad_parser.parse_kicad_pcb = g
        if hasattr(m, "parse_kicad_pcb"): m.parse_kicad_pcb = kicad_parser.parse_kicad_pcb
    return MOD[name]
def run(cmd, log, timeout=600):
    for name in ("check_orphan_stubs", "check_cycles"):
        i = next((i for i, c in enumerate(map(str, cmd)) if c.endswith(name + ".py")), None)
        if i is None: continue
        m = lade(name); o = io.StringIO(); a = sys.argv; sys.argv = [str(c) for c in cmd[i:]]
        try:
            with contextlib.redirect_stdout(o), contextlib.redirect_stderr(o): code = m.main() or 0
        except SystemExit as e: code = e.code or 0
        finally: sys.argv = a
        log.write_text("CMD (im Prozess): " + " ".join(map(str, cmd)) + "\n" + o.getvalue() + f"\nEXIT={code}\n", encoding="utf-8"); return code
    return alt(cmd, log, timeout)
v.run = run
if __name__ == "__main__": sys.exit(v.main())
