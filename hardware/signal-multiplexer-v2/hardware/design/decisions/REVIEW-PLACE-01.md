# REVIEW-PLACE-01: Welche Grobanordnung bekommt mux-v2, und darf die Platzierung ins Routing?

## Varianten (200 × 140 mm, 18 Gruppen)

| Variante | Anordnung | Bild |
|---|---|---|
| V1 | Oben vier Prüfspitzen, links daneben Multimeter und Generator. Unten links die Leistungspfade A, B, Last. Unten rechts Pico, LAN und 24-V-Versorgung | ![V1](bilder/V1.png) |
| V2 | Wie V1, untere Hälfte gespiegelt: Leistung rechts, Logik links | ![V2](bilder/V2.png) |
| V3 | Wie V1, Reihenfolge der Leistungspfade umgekehrt: Last, B, A | ![V3](bilder/V3.png) |

Leitungslängen (minimaler Baum je Netz, Manhattan):

| Netzklasse | V1 | V2 | V3 |
|---|---:|---:|---:|
| DMM- und Messbusse | 1427 mm | 1712 mm | 1416 mm |
| ISENSE, IS_RAW, OC | 812 mm | 628 mm | 761 mm |
| ADC- und Kopfsignale | 1125 mm | 1524 mm | 1125 mm |
| Treiberbus | 999 mm | 1081 mm | 1335 mm |
| Spulenleitungen | 1519 mm | 1505 mm | 1443 mm |
| LAN und SPI | 330 mm | 330 mm | 330 mm |
| alle Signale | 8785 mm | 9352 mm | 8983 mm |

V2 und V3 sind nur als gespiegelte Lage gerechnet, nicht als fertige Platzierung.

## Empfehlung

V1: kürzeste Messleitungen, der Vierleiteranschluss des Multimeters liegt direkt über den Shunts, die Leistungsmasse bleibt in einer Ecke.

## Fragen

| Nr. | Frage |
|---|---|
| F1 | Welche Grobanordnung gilt? |
| F2 | Erfüllt die Platzierung innerhalb der Gruppen die Regeln in `design-blocks.json` und die Datenblätter? Lagen in `generator/poses.json` (Teil: x, y, Drehung in mm, Ursprung oben links, y nach unten), Geometrie in `.tools/layout-output/geo.json`, Vorschau mit `generator/view.py`. |
| F3 | Sind Strompfade, PGND-Insel und Trennstelle der 24-V-Seite so umsetzbar? |
| F4 | Bestätigst du die Standardrechte für Phase 3 und 4 (Platzieren, Routen, Kandidaten annehmen)? Kein Commit ohne Luis. |
| F5 | Darf statt `route_group_signals.py` ein projekteigener Router (`generator/router.cpp`, Verhandlungsverfahren mit Raster 0,1 mm, oktilinear) die Stufen 2a und 2b legen? Grund: Das Skript des Techtrees kam an drei Gruppen in 100 s zu keinem Ergebnis. Die Reihenfolge der Stufen und die Prüfungen (`check_track_geometry.py`, native DRC, KRT) bleiben. |

## Ergebnis (Fable, 23.12.2026)

F1 decided: **V1**. F2 und F3: umsetzbar nach den Änderungen B1, B2 und W1. F4 decided: Platzieren, Routen und Annehmen von Kandidaten in den Arbeitsdateien ist erlaubt. Nicht erlaubt: Commit oder Push ohne Luis, Umriss, Netzliste oder Stückliste ohne Review, Fertigung. F5 decided: `generator/router.cpp` für die Stufen 2a und 2b mit Auflagen. 50-Ω-Netze, LAN-Paare, Quarz und Kelvin-Leitungen bleiben geskriptet in Stufe 1. L2-Spalt und Trennstelle gehen als Sperrflächen ein. DMM-Zweig mindestens 1 mm, GEN mindestens 0,5 mm. Quelltext-Hash und Aufruf je Lauf festhalten. Annahme nur nach `check_track_geometry.py`, nativer DRC und KRT.

| Nr. | Schwere | Befund | Umsetzung |
|---|---|---|---|
| B1 | blockierend | Prüfspitze 2 bis 4: 50-Ω-Netze kreuzen sich auf L1 | Kante einheitlich Oszilloskop, Prüfspitze, HEAD. K_n01 überall wie bei Prüfspitze 1 |
| B2 | blockierend | INA240 sitzt im Leistungskupfer | INA240 mit C603, R604 und R619 oberhalb von y = 67,4 mm auf der GND-Seite, Kelvin-Paar gebündelt über den Spalt |
| W1 | wichtig | LAN-Paare und Quarz auf L1 nicht führbar | RX-Teile gestapelt in der Reihenfolge der Leitungen, Freiraum für TX, Quarz oberhalb der SPI-Pins |
| W2 | wichtig | SMA-Raster 11 mm zu eng für einen Drehmomentschlüssel | Raster 13,5 mm. Der Umriss bleibt gleich |
| K1 | klein | K406 rechts von K402 | Gewicht des DMM-Zweigs erhöht |
| K2 | klein | ADC-RC-Glieder an den Prüfspitzen | Hingenommen, Abweichung in `design-blocks.json` |
| K3 | klein | Umweg von LD_OUT | K801 um 90° gedreht |
| K4 | klein | R802 und JP801 | gleich ausgerichtet über der Inselkante |
| K5 | klein | D601 nah an H3 | 0,75 mm nach oben, mehr Platz ist nicht vorhanden |
| K6 | Hinweis | R605 bis R608 bei 0,49 A mit 2,4 W überlastet | Trifft nicht zu: D603 und D604 liegen parallel und begrenzen die Spannung auf etwa 0,8 V, das sind 64 mW am 10-Ω-Shunt |
| K7 | Hinweis | R611/R711 an der Nenngrenze | 1206 mit 250 mW (C17891) |
| K8 | Hinweis | C905: 1,8 mm zwischen den Pads statt 3 mm | Ausnahme eingetragen. Die Trennung ist eine Funktionsisolation für 24 V SELV, C905 hält 2 kV |
