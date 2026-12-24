"""Pad-Lagen je Netz aus poses.json: pads.py <Netz-Regex> ..."""
import json, sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import spec, place
geo = json.load(open(".tools/layout-output/geo.json")); poses = json.load(open("generator/poses.json"))
def at(r, p):
    x, y, a = poses[r][:3]; return [(round(x + place.rotp(a, q[1], q[2])[0], 2), round(y + place.rotp(a, q[1], q[2])[1], 2)) for q in geo[r]["pads"] if str(q[0]) == str(p)]
if __name__ == "__main__":
    for n in spec.NETS:
        if any(re.fullmatch(e, n) for e in sys.argv[1:]): print(n, *[f"{r}.{p}{a}".replace(" ", "") for r, p in spec.NETS[n] if r in poses for a in at(r, p)])
