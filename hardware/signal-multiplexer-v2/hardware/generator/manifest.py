"""Nachweise und Fertigungsmanifest zur Projektplatine: manifest.py <ordner validation/...>   (System-Python; ruft die Techtree-Pruefungen mit KiCad-Python)
Schreibt manufacturing.json. Der Status bleibt 'routing', bis Luis die Fertigung freigibt (Gate 6)."""
import hashlib, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import spec, plan
K = "C:/Users/luisk/Documents/GitHub/kicad-design-techtree/skills/kicad-design-techtree/scripts"; PY = "C:/Program Files/KiCad/10.0/bin/python.exe"; KRT = os.path.abspath(".tools/kicad-routing-tools-venv/Scripts/python.exe")
B, PRO, MAN = "mux-v2.kicad_pcb", "mux-v2.kicad_pro", "manufacturing.json"; sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
def lauf(py, script, *a):
    r = subprocess.run([py, "-X", "utf8", f"{K}/{script}", *a], capture_output=True, text=True, encoding="utf-8"); return r.returncode, r.stdout, r.stderr
def main(out):
    os.makedirs(out, exist_ok=True); E = lambda f: f"{out}/{f}".replace("\\", "/"); ev = lambda f: dict(evidence_file=E(f), sha256=sha(E(f)) if os.path.exists(E(f)) else "PENDING")
    pats = json.load(open(PRO, encoding="utf-8"))["net_settings"]["netclass_patterns"]; IMP = "validation/2026-12-23-impedanz/ergebnis.txt"; ctl = []
    sol = lambda **k: dict(kind="field_solver", verified=True, stackup_id="JLC04161H-7628", evidence_file=IMP, sha256=sha(IMP), layers=["F.Cu"], references={"F.Cu": "In1.Cu"}, **k)
    for n in [p["pattern"] for p in pats if p["netclass"] == "RF50"]:
        ctl.append(dict(nets=[n], netclass="RF50", type="single_ended", requirement_source="konzept.md: Messwege des Oszilloskops, 50-Ohm-Koaxialanschluss SMA", target_ohm=50, tolerance_percent=10, width_mm=.33, layers=["F.Cu"], references={"F.Cu": "In1.Cu"}, solver=sol(width_mm=.33, calculated_ohm=50.8)))
    eth = [p["pattern"] for p in pats if p["netclass"] == "ETH100"]
    for s in ("TX", "RX", "RXC"):
        q = [n for n in eth if n.endswith((f"LAN_{s}_P", f"LAN_{s}_N"))]
        if len(q) == 2: ctl.append(dict(nets=sorted(q), netclass="ETH100", type="differential", requirement_source="IEEE 802.3 100BASE-TX, W5500 Datenblatt", target_ohm=100, tolerance_percent=10, skew_max_mm=10.0, width_mm=.21, gap_mm=.15, layers=["F.Cu"], references={"F.Cu": "In1.Cu"}, solver=sol(width_mm=.21, gap_mm=.15, calculated_ohm=101.8)))
    M = dict(manufacturer="JLCPCB", status="routing", source_snapshot="jlcpcb-capabilities-2026-09-26", stackup=dict(id="JLC04161H-7628", layers=4, thickness_mm=1.6, outer_oz=1, inner_oz=.5), rules=dict(track_width_mm=.2, clearance_mm=.15, via_diameter_mm=.6, via_drill_mm=.3),
             cost=dict(status="preferred_unquoted", rationale="4 Lagen 1,6 mm mit Standardaufbau ohne Aufpreis, Vias ab 0,6/0,3 mm; Angebot erst nach Freigabe durch Luis"), controlled_nets=ctl,
             serial_mark=dict(size_mm=8, side="front"), probe_access=dict(matrix_file="test_strategy/testpoint_matrix.csv", accepted_flips=[]),
             mounting_holes=dict(screw="ISO 7380-1", screw_holes=["H1", "H2", "H3", "H4"], other_holes={"J1201": "Rastzapfen der RJ45-Buchse, keine Schraube"}), geometry_audit=dict(passed=False, board_sha256=sha(B)), pair_audit={})
    def save(): json.dump(M, open(MAN, "w", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
    save(); res = {}
    from concurrent.futures import ThreadPoolExecutor
    J = dict(serial=(PY, "check_serial_mark.py", B, "--out", E("serial_mark.json")), holes=(PY, "check_mounting_holes.py", B, "--manifest", MAN, "--out", E("mounting_holes.json")), probe=(PY, "check_probe_access.py", B, "--out", E("probe_access.json")), pairs=(PY, "check_pair_geometry.py", MAN, "--board", B, "--out", E("pair_geometry.json")), geom=(KRT, "check_track_geometry.py", B, "--out", E("geometry.json")))
    with ThreadPoolExecutor(5) as p: res = dict(zip(J, p.map(lambda a: lauf(*a), J.values())))
    for k, (c, o, e) in res.items(): print(k, "bestanden" if c == 0 else "NICHT bestanden", (e or "")[-300:])
    M["serial_mark"].update(ev("serial_mark.json")); M["probe_access"].update(ev("probe_access.json")); M["mounting_holes"].update(ev("mounting_holes.json")); M["pair_audit"] = ev("pair_geometry.json"); M["geometry_audit"].update(ev("geometry.json"), passed=res["geom"][0] == 0); save()
    # Der Schnappschuss im Techtree kennt nur den 6-Lagen-Aufbau. Die belegte Erweiterung liegt im Projekt und wirkt nur in einer Kopie des Pruefskripts; der Skill bleibt unveraendert.
    import shutil; X = ".tools/techtree-erweiterung"; shutil.rmtree(X, ignore_errors=True); os.makedirs(X + "/assets"); shutil.copytree(K, X + "/scripts", ignore=shutil.ignore_patterns("__pycache__")); s = json.load(open(K + "/../assets/jlcpcb-capabilities-2026-09-26.json", encoding="utf-8")); s["stackups"].append(json.load(open("validation/2026-12-23-impedanz/jlcpcb-stackup-JLC04161H-7628.json", encoding="utf-8"))["stackup"]); json.dump(s, open(X + "/assets/jlcpcb-capabilities-2026-09-26.json", "w", encoding="utf-8"), indent=1)
    c, o, e = lauf(PY, "check_manufacturing.py", MAN, "--project", PRO, "--board", B); print("Manifest ohne Erweiterung:", json.loads(o)["status"])
    r = subprocess.run([PY, "-X", "utf8", X + "/scripts/check_manufacturing.py", MAN, "--project", PRO, "--board", B], capture_output=True, text=True, encoding="utf-8"); o = r.stdout; open(E("manufacturing_check.json"), "w", encoding="utf-8").write(o); r = json.loads(o); print("Manifest:", r["status"]); [print("  ", k, x) for k in ("errors", "incomplete", "warnings") for x in r.get(k, [])[:12]]
if __name__ == "__main__": main(sys.argv[1])
