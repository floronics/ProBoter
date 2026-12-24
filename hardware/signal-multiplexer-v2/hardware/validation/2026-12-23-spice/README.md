# SPICE-Prüfungen, 23.12.2026

Werkzeug: ngspice im Stapelbetrieb. Die Modelle sind Ersatzmodelle aus Datenblattwerten, keine Herstellermodelle. Die Ergebnisse sind Rechnungen, keine Messungen.

| Datei | Frage | Ergebnis |
|---|---|---|
| `dig.cir` | Strom im Durchgangstest bei ±30 V, ungünstigster BSP149 (Vth −2,1 V), 100 Ω | 18,1 mA, Grenze 20 mA (D5) |
| `cap.cir` | Kapazität der Klemmung am Generator über der Vorspannung | 7 pF bei 4 V laut Datenblatt, etwa 15 pF bei 0 V (Schätzung), Grenze 20 pF (E8) |
| `gen.cir` | ±30 V am Generatoreingang über den PTC | Klemmung hält, PTC löst aus |
| `pre.cir`, `pre_22.cir` | Vorverstärker, Verstärkung und Bandbreite | 39,9 dB, 43 Hz bis 1,16 MHz (M10) |
| `sw.py` | Einschalten des Halbleiterschalters gegen den sicheren Arbeitsbereich, Abschalten über den PNP | im sicheren Arbeitsbereich, Abschalten in etwa 10 µs |
| `step.py` | Zuschalten von K_PSU auf den geladenen Elko bei gesperrtem Schalter | 0,7 V am Ausgang statt 2 V ohne PNP |

Offen: BSP149 bei hoher Temperatur ist nur mit Datenblattgrenzen gerechnet. Die Messung am Muster steht in Test T09.
