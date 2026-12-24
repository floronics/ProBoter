"""Ausschnitt der Platine als Bild: bild.py <board> <png> <x0,y0,x1,y1> <lagen> [dpi]   (System-Python; mm ab linker oberer Platinenecke)"""
import sys, subprocess, os, tempfile
from PIL import Image
b, out, r, lay = sys.argv[1:5]; dpi = int(sys.argv[5]) if len(sys.argv) > 5 else 300; x0, y0, x1, y1 = map(float, r.split(",")); d = tempfile.mkdtemp(); p = os.path.join(d, "x.pdf")
subprocess.run(["C:/Program Files/KiCad/10.0/bin/kicad-cli.exe", "pcb", "export", "pdf", "--mode-single", "--layers", lay, "--theme", "KiCad Default", "-o", p, b], check=True, capture_output=True)
subprocess.run(["pdftoppm", "-r", str(dpi), "-singlefile", "-png", p, os.path.join(d, "x")], check=True, capture_output=True); k = dpi / 25.4
Image.open(os.path.join(d, "x.png")).convert("RGB").crop([int((v + o) * k) for v, o in ((x0, 40), (y0, 30), (x1, 40), (y1, 30))]).save(out); print(out)
