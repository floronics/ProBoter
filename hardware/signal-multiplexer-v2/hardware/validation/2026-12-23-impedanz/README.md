# Impedanz der Leitungen auf L1, 23.12.2026

- **Aufbau:** JLC04161H-7628, L1 über der Massefläche L2. Prepreg 0,2104 mm mit εr 4,4, Kupfer 35 µm, Lötstopp 20 µm mit εr 3,8.
- **Rechnung:** 2D-Feldlösung mit `python -X utf8 generator/impedanz.py`, Ausgabe in [ergebnis.txt](ergebnis.txt).

| Leitung | Breite | Spalt | GND auf L1 | Ergebnis | Ziel |
|---|---|---|---|---|---|
| 50 Ω einzeln | 0,33 mm | – | 0,2 mm | 50,8 Ω | 50 Ω ± 10 % |
| LAN differenziell | 0,21 mm | 0,15 mm | 0,2 mm | 101,8 Ω | 100 Ω ± 10 % |
| LAN differenziell, vorher | 0,17 mm | 0,15 mm | 0,2 mm | 110,0 Ω | an der Grenze, deshalb geändert |

**Grenzen:** Die Rechnung nimmt rechteckige Leiter an. Die Ätzflanke und die Toleranz des Prepregs sind nicht enthalten. Den Endwert legt JLCPCB mit der Option „Impedance Control" fest. Vor der Bestellung ist der JLCPCB-Rechner gegenzuprüfen.
