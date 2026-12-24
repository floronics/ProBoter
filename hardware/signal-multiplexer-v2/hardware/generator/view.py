"""view.py <geo> <poses> <png> [zoom] [x0,y0,x1,y1] [netz-regex,...]"""
import sys, json, place
a = sys.argv; place.draw(dict(json.load(open(a[1])), SN=dict(fp='SN', box=[-4.6, -4.6, 4.6, 6.7], pads=[])), {k: tuple(v) for k, v in json.load(open(a[2])).items()}, a[3], float(a[4]) if len(a) > 4 else 8, tuple(float(v) for v in a[5].split(",")) if len(a) > 5 else (-3, -9, 203, 149), a[6].split(",") if len(a) > 6 else ())
