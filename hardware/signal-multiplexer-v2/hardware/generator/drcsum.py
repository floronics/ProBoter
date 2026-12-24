import json, sys, collections
r = json.load(open(sys.argv[1], encoding="utf-8")); n = int(sys.argv[2]) if len(sys.argv) > 2 else 6; skip = sys.argv[3].split(",") if len(sys.argv) > 3 else []
for k in ("violations", "unconnected_items", "schematic_parity"):
    c = collections.defaultdict(list)
    for v in r.get(k, []): c[(v["severity"], v["type"])].append(v)
    print(k, sum(map(len, c.values())))
    for (s, t), vs in sorted(c.items()):
        print("  ", s, t, len(vs))
        if t in skip or k == "unconnected_items": continue
        for v in vs[:n]: print("      ", " | ".join(i["description"][:70] + " @%.1f,%.1f" % (i["pos"]["x"] - 40, i["pos"]["y"] - 30) for i in v["items"]))
