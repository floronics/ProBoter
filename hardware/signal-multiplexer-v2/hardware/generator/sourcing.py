"""Beschaffungspruefung: Teile, Menge, Bestand fuer die Bestueckung (Katalog-Abzug von JLCPCB), Reichweite fuer 5 Platinen, Zweitquelle nach MPN-Gehaeuse.
sourcing.py <components.sqlite> <ziel.csv>"""
import sys, os, sqlite3, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import spec
c = sqlite3.connect(f"file:{sys.argv[1]}?mode=ro&immutable=1", uri=True); g = collections.OrderedDict()
for r, (sym, val, fp, f) in spec.PARTS.items():
    if r.startswith("TP") or r.startswith("H") and r[1:].isdigit() or "LCSC" not in f and not f.get("MPN"): continue
    g.setdefault((f.get("LCSC", ""), f.get("MPN", ""), val), []).append(r)
w = csv.writer(open(sys.argv[2], "w", encoding="utf-8-sig", newline=""), delimiter=";"); w.writerow("LCSC MPN Wert Menge Bestand Reichweite_Platinen Kategorie Hersteller Refs Datenblatt".split()); bad = []
for (l, m, v), rs in g.items():
    q = c.execute("select mfr_part,stock,basic,manufacturer,datasheet from components where lcsc=?", (l,)).fetchone() if l else None
    st = q[1] if q else None; w.writerow([l, m, v, len(rs), st if st is not None else "nicht im Katalog", st // len(rs) if st else 0, "" if not q else "Basic" if q[2] else "Extended", q[3] if q else "", " ".join(rs), q[4] if q else ""])
    if not q or st < 10 * len(rs): bad.append((l, m, v, len(rs), st, " ".join(rs)[:60]))
    elif q[0].replace(" ", "").upper() != m.replace(" ", "").upper(): bad.append(("MPN weicht ab", l, m, q[0]))
print(len(g), "Positionen,", sum(map(len, g.values())), "Teile"); print(*bad, sep="\n")
