"""DRC-Bericht lesen: drcshow.py <drc.json> [mit-silk]   Koordinaten ab linker oberer Ecke der Platine"""
import json, sys, collections
r = json.load(open(sys.argv[1], encoding="utf-8")); f = lambda v: " | ".join(i["description"][:58] + " @%.2f,%.2f" % (i["pos"]["x"] - 40, i["pos"]["y"] - 30) for i in v["items"])
print(dict(collections.Counter(v["type"] for v in r["violations"])), "offen", len(r["unconnected_items"]), "Schaltplan", len(r.get("schematic_parity", [])))
for v in r["unconnected_items"]:
    if ",155.00" not in f(v): print("OFFEN", f(v))
n = collections.Counter()
for v in r["violations"]:
    n[v["type"]] += 1
    if n[v["type"]] > 12: continue
    if (len(sys.argv) > 2 or not v["type"].startswith("silk")) and ",155.00" not in f(v): print(v["type"], v["description"][-52:], "|", f(v))
