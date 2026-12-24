"""Funktionstext der Relais-LEDs (E12): silk_led.py <board> <ziel>
D607/D707 leuchten, wenn K601/K701 den Ausgang einschaltet. D608/D708 leuchten, wenn K602/K702 anzieht: Der Ruhekontakt oeffnet, der 10-Ohm-Shunt ist aktiv."""
import sys, pcbnew
B = pcbnew.LoadBoard(sys.argv[1]); F = pcbnew.FromMM
vor = {t.GetText() for t in B.GetDrawings() if t.GetClass() == "PCB_TEXT"}
for s, x, y in (("EIN A", 24.25, 93.15), ("EIN B", 71.25, 93.15), ("10R EIN", 42.0, 61.95), ("10R EIN", 89.0, 61.95)):
    assert s not in vor, s + " steht schon auf der Platine"
    t = pcbnew.PCB_TEXT(B); t.SetText(s); t.SetLayer(pcbnew.F_SilkS); t.SetTextSize(pcbnew.VECTOR2I(F(.9), F(.9))); t.SetTextThickness(F(.15)); t.SetPosition(pcbnew.VECTOR2I(F(x + 40), F(y + 30))); B.Add(t)
B.SetFileName(sys.argv[2]); pcbnew.SaveBoard(sys.argv[2], B); print("LED-Texte gesetzt")
