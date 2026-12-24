# SPICE-Prüfungen, 24.12.2026

Nachträge zum [Lauf vom 23.12.2026](../2026-12-23-spice/README.md) nach dem Review von Fable (F-05, F-23). Werkzeug: ngspice 46 im Stapelbetrieb. Die Modelle sind Ersatzmodelle aus Datenblattwerten. Die Ergebnisse sind Rechnungen, keine Messungen.

| Datei | Frage | Ergebnis |
|---|---|---|
| `dig.py`, `dig.txt` | Strom im Durchgangstest bei ±30 V, jetzt mit Messzweig (R103, D102) und warmem BSP149 | 120 Ω und 22 kΩ: 16,6 mA (25 °C) und 18,8 mA (100 °C), Grenze 20 mA (D5). Die alten Werte 100 Ω und 10 kΩ ergaben 21,0 und 23,6 mA. |
| `sw.txt` | Ausgabe von `../2026-12-23-spice/sw.py`: Einschalten gegen den sicheren Arbeitsbereich | Mit 18 kΩ höchstens 44 % der 100-µs-Grenze bei Einschaltdauern bis 88 µs, 50 K Erwärmung bei Kurzschluss an 30 V |

`dig.txt` ersetzt den Wert 18,1 mA aus `dig.cir` vom 23.12.2026. Dort fehlte der Strom durch den Messzweig.

Die Spalte `SOA1ms` in `sw.txt` vergleicht mit der 1-ms-Kennlinie und liegt über 100 %. Sie gilt nicht für diese Pulse, denn kein Einschaltvorgang dauert länger als 123 µs.

Annahmen: Temperaturgang von Vth −3,7 mV/K. Die Messung am Muster steht in Test T09.
