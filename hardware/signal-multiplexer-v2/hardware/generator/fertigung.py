"""Fertigungspaket fuer JLCPCB erzeugen: Gerber, Bohrdaten, Stueckliste, Bestueckungsdatei, Bestueckungszeichnung.
Aufruf (KiCad-Python): fertigung.py <board> <zielordner>
Bricht ab, wenn DRC, Schaltplanabgleich, Seriennummernfeld, Schraubbohrungen, Vias in Loetpaste oder der Bestueckungsdruck im Plot nicht bestanden sind. Der Zielordner darf nicht existieren.
Bestellt nichts und laedt nichts hoch. Freigabe (Gate 6) nur durch Luis."""
import collections, csv, hashlib, json, math, os, re, subprocess, sys, zipfile, pcbnew
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import zeichnung
KRT = os.path.abspath(".tools/kicad-routing-tools-venv/Scripts/python.exe"); KORR = "fertigung/drehkorrekturen.csv"
CLI = r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"; K = r"C:\Users\luisk\Documents\GitHub\kicad-design-techtree\skills\kicad-design-techtree\scripts"
LAGEN = "F.Cu,In1.Cu,In2.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts"
def lauf(*a):
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: raise SystemExit(f"fehlgeschlagen: {' '.join(map(str, a[:4]))}\n{r.stdout[-800:]}{r.stderr[-800:]}")
def main(B, Z):
    if os.path.exists(Z): raise SystemExit(f"{Z} gibt es schon, bitte neuen Ordner nennen")
    G = os.path.join(Z, "gerber"); os.makedirs(G); N = "mux-v2"
    # Tor: DRC mit Schaltplanabgleich, Seriennummer, Schraubbohrungen
    lauf(CLI, "pcb", "drc", "--schematic-parity", "--severity-all", "--format", "json", "-o", os.path.join(Z, "drc.json"), B)
    d = json.load(open(os.path.join(Z, "drc.json"), encoding="utf-8")); n = [len(d.get(k, [])) for k in ("violations", "unconnected_items", "schematic_parity")]; print("DRC Fehler/offen/Schaltplan", n)
    if any(n): raise SystemExit("DRC nicht sauber")
    lauf(sys.executable, "-X", "utf8", os.path.join(K, "check_serial_mark.py"), B, "--out", os.path.join(Z, "serial_mark.json")); print("Seriennummernfeld bestanden")
    lauf(sys.executable, "-X", "utf8", os.path.join(K, "check_mounting_holes.py"), B, "--manifest", "manufacturing.json", "--out", os.path.join(Z, "mounting_holes.json")); print("Schraubbohrungen bestanden")
    lauf(sys.executable, "-X", "utf8", "generator/via_paste.py", B); lauf(KRT, "-X", "utf8", "generator/druck_check.py", B); print("Vias in Loetpaste und Bestueckungsdruck in den Gerber-Daten bestanden")   # druck_check braucht shapely
    # Gerber ohne Neufuellung: geplottet wird genau die geprueft gefuellte Platine
    lauf(CLI, "pcb", "export", "gerbers", "-o", G + os.sep, "--layers", LAGEN, "--subtract-soldermask", "--use-drill-file-origin", B)
    lauf(CLI, "pcb", "export", "drill", "-o", G + os.sep, "--format", "excellon", "--drill-origin", "plot", "--excellon-units", "mm", "--excellon-separate-th", "--generate-map", "--map-format", "gerberx2", B)
    with zipfile.ZipFile(os.path.join(Z, N + "_gerber.zip"), "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(os.listdir(G)):
            if not f.endswith(("-drl_map.gbr", ".gbrjob")): zf.write(os.path.join(G, f), f)   # Bohrplaene und Job-Datei nicht hochladen (F-35)
    soll = {f"{N}-{x}" for x in ("F_Cu.gtl", "In1_Cu.g1", "In2_Cu.g2", "B_Cu.gbl", "F_Paste.gtp", "B_Paste.gbp", "F_Silkscreen.gto", "B_Silkscreen.gbo", "F_Mask.gts", "B_Mask.gbs", "Edge_Cuts.gm1", "PTH.drl", "NPTH.drl")}
    with zipfile.ZipFile(os.path.join(Z, N + "_gerber.zip")) as zf:
        kaputt = [x for x in zf.namelist() if not zf.read(x).rstrip().endswith(b"M30" if x.endswith(".drl") else b"M02*")]   # Endezeichen fehlt: Datei abgeschnitten
        if set(zf.namelist()) != soll or kaputt: raise SystemExit(f"Archiv unvollstaendig: {soll ^ set(zf.namelist())} {kaputt}")
    print("Gerber und Bohrdaten", len(os.listdir(G)), "Dateien")
    zeichnung.main(B, Z, N)   # Bestueckungszeichnung mit allen Referenzen, Druck beider Seiten
    b = pcbnew.LoadBoard(B); o = b.GetDesignSettings().GetAuxOrigin(); T = pcbnew.ToMM; L = collections.OrderedDict(); P = []; D = []; ohne = []; KT = list(csv.DictReader(open(KORR, encoding="utf-8")))
    for f in sorted(b.GetFootprints(), key=lambda f: (re.sub(r"\d", "", f.GetReference()), int(re.sub(r"\D", "", f.GetReference()) or 0))):
        t = f.GetFieldsText(); r = f.GetReference()
        if f.IsDNP() or not t.get("LCSC"):
            if not f.IsDNP() and not re.match(r"(FID|H|JP|TP)\d+$", r): raise SystemExit(f"{r} hat keine LCSC-Nummer und waere still weggefallen")
            ohne.append(r); continue
        e = L.setdefault(t["LCSC"], dict(wert=f.GetValue(), refs=[], fp=str(f.GetFPID().GetLibItemName()), mpn=t.get("MPN", ""), jlc=t.get("JLC", ""))); e["refs"].append(r)
        k = f.GetPosition(); ec = []
        for p in f.Pads():   # Lage = Mitte der Pads, nicht der Anker (F-33). Zapfen ohne Nummer zaehlen nicht. Kanten einzeln lesen: BOX2I.Merge liefert aus Python falsche Werte
            if p.GetNumber(): g = p.GetBoundingBox(); ec.append((int(g.GetLeft()), int(g.GetTop()), int(g.GetRight()), int(g.GetBottom())))
        q = pcbnew.VECTOR2I((min(e_[0] for e_ in ec) + max(e_[2] for e_ in ec)) // 2, (min(e_[1] for e_ in ec) + max(e_[3] for e_ in ec)) // 2); treffer = [z for z in KT if re.search(z["footprint_muster"], e["fp"])]
        if len(treffer) > 1: raise SystemExit(f"{r}: mehrere Drehkorrekturen passen")
        z = treffer[0] if treffer else None; w0 = f.GetOrientationDegrees() % 360; w1 = (w0 + (float(z["korrektur_grad"]) if z else 0)) % 360
        P.append((r, f"{T(q.x - o.x):.4f}mm", f"{-T(q.y - o.y):.4f}mm", "Bottom" if f.IsFlipped() else "Top", f"{w1:g}", e["fp"])); p1 = f.FindPadByNumber("1"); tht = any(p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH for p in f.Pads()); ers = ""
        if not p1: p1 = f.FindPadByNumber(min(p.GetNumber() for p in f.Pads() if re.match("[A-Z]", p.GetNumber()))); ers = f"Pin {p1.GetNumber()} (kein Pin 1)"   # K801: A1, A2, 13, 14
        if p1 and (tht or z or not re.match(r"[RC]_\d|L_|Fuse|Ferrite", e["fp"]) and r[0] not in "RF"):
            c = p1.GetPosition(); dx, dy = T(c.x - q.x), T(c.y - q.y); richtung = lambda dx, dy: " ".join(x for x in ("oben" if dy < -.35 * max(abs(dx), abs(dy)) else "unten" if dy > .35 * max(abs(dx), abs(dy)) else "", "links" if dx < -.35 * max(abs(dx), abs(dy)) else "rechts" if dx > .35 * max(abs(dx), abs(dy)) else "") if x); ort = richtung(dx, dy) if math.hypot(dx, dy) > .2 else ""
            X_ = [(T(p.GetPosition().x - q.x), T(p.GetPosition().y - q.y), T(p.GetBoundingBox().GetWidth()), T(p.GetBoundingBox().GetHeight())) for p in f.Pads()]   # alle Pads und Zapfen
            passt = []
            for g_ in (90, 180, 270):   # Padbild um seine Mitte gedreht: passt es auf sich selbst?
                cs, sn = {90: (0, 1), 180: (-1, 0), 270: (0, -1)}[g_]; dr = [(x * cs + y * sn, -x * sn + y * cs, *((w_, h_) if g_ == 180 else (h_, w_))) for x, y, w_, h_ in X_]
                if all(any(math.hypot(a[0] - c_[0], a[1] - c_[1]) < .15 and abs(a[2] - c_[2]) < .3 and abs(a[3] - c_[3]) < .3 for c_ in X_) for a in dr): passt.append(str(g_))
            kb = [g for g in f.GraphicalItems() if g.GetLayer() == pcbnew.F_Fab and g.GetClass() == "PCB_SHAPE"]; kx = [(int(g.GetBoundingBox().GetLeft()), int(g.GetBoundingBox().GetTop()), int(g.GetBoundingBox().GetRight()), int(g.GetBoundingBox().GetBottom())) for g in kb]; koerper = ""
            if kx:
                vx, vy = T((min(a[0] for a in kx) + max(a[2] for a in kx)) / 2 - q.x), T((min(a[1] for a in kx) + max(a[3] for a in kx)) / 2 - q.y)
                if math.hypot(vx, vy) > .7: koerper = f"Koerper ragt nach {richtung(vx, vy)} ({math.hypot(vx, vy):.1f} mm)"
            if not ort and not koerper: raise SystemExit(f"{r}: kein Merkmal fuer die Drehlage")
            fn = ers or "ohne Polung" if ers or t["LCSC"] == "C45961" else "Kathode" if len(ec) == 2 and e["fp"].startswith(("D_", "LED_")) else "Plus" if e["fp"].startswith("CP_") else ""; D.append((r, e["fp"], t["LCSC"], ort or "in der Mitte", koerper, "/".join(passt), fn, p1.GetNetname().split("/")[-1], f"{w0:g}", z["korrektur_grad"] if z else "", f"{w1:g}", ("belegt" if t["LCSC"] in z["belegt_fuer"].split(";") else "vermutet") if z else "keine Angabe", f"{math.hypot(T(q.x - k.x), T(q.y - k.y)):.2f}", "ja" if tht else "nein"))
    with open(os.path.join(Z, N + "_bom.csv"), "w", newline="", encoding="utf-8-sig") as h:
        w = csv.writer(h); w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #", "MPN", "Library", "Quantity"]); [w.writerow([e["mpn"] or e["wert"], ",".join(e["refs"]), e["fp"], c, e["mpn"], e["jlc"], len(e["refs"])]) for c, e in L.items()]
    with open(os.path.join(Z, N + "_cpl.csv"), "w", newline="", encoding="utf-8-sig") as h:
        w = csv.writer(h); w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"]); [w.writerow(p[:5]) for p in P]
    with open(os.path.join(Z, N + "_drehpruefung.csv"), "w", newline="", encoding="utf-8-sig") as h:   # Soll fuer die Vorschau von JLCPCB, Ansicht von oben
        w = csv.writer(h); w.writerow(["Designator", "Footprint", "LCSC", "Pin 1 liegt", "Merkmal Koerper", "passt auch gedreht um", "Pin 1 ist", "Netz an Pin 1", "Winkel KiCad", "Korrektur", "Winkel in der Datei", "Stand der Korrektur", "Abstand Anker zur Mitte mm", "bedrahtet", "Vorschau geprueft"]); [w.writerow([*d, ""]) for d in D]
    print("Drehpruefung", len(D), "Teile, davon mit Korrektur", sum(bool(d[9]) for d in D), "| Lage nicht am Anker", sum(float(d[12]) > .1 for d in D), "| passt auch verdreht", sum(bool(d[5]) for d in D))
    print("Stueckliste", len(L), "Zeilen,", len(P), "Teile; ohne LCSC-Nummer:", ", ".join(sorted({re.sub(r"\d+", "", r) for r in ohne})), len(ohne))
    with open(os.path.join(Z, "pruefsummen.csv"), "w", newline="", encoding="utf-8") as h:
        w = csv.writer(h); w.writerow(["datei", "sha256"]); w.writerow([os.path.basename(B), hashlib.sha256(open(B, "rb").read()).hexdigest()])
        for r, _, fs in os.walk(Z):
            for f in sorted(fs):
                if f != "pruefsummen.csv": p = os.path.join(r, f); w.writerow([os.path.relpath(p, Z).replace("\\", "/"), hashlib.sha256(open(p, "rb").read()).hexdigest()])
    print("Paket in", Z)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
