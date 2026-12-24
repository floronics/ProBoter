# REVIEW-FINAL-06: Sind R-05 bis R-11 im Entwurf behoben, ohne neue Fehler?

Prüfer: Fable, Stufe „Extra High". Das Ergebnis steht in [fehlerliste.md](../fehlerliste.md), Runde 6. Der Prüfer schreibt nur diese eine Datei. Einstufung und Bestehensregel wie in [REVIEW-FINAL-01](REVIEW-FINAL-01.md).

## Anlass

Luis hatte R-06 bis R-11 am 24.12.2026 angenommen und R-05 mit „12 A passt" geschlossen. Danach hat Luis das zurückgenommen: „versuch mal lieber die ich jetzt gerade angenommen habe, nochmal zu verbessern. Die 7". Für R-07 hat Luis XT60 am Ausgang LAST erlaubt. Das weicht von L9 ab (Abweichung A10 im [README](../../README.md)). Die Bauteilwahl hat Fable in [REVIEW-SCH-02](REVIEW-SCH-02.md) entschieden.

## Gegenstand

| Was | Datei |
|---|---|
| Platine | `mux-v2.kicad_pcb`, sha256 `7b797cc1e9c433b2a34ae11ca5deeb06dc7574198317ce9c10a4ac33476013cc` |
| Platine aus Runde 5 zum Vergleich | `git show bc86a97:hardware/signal-multiplexer-v2/hardware/mux-v2.kicad_pcb`, sha256 `a647fafb…` |
| Schaltplan | `mux-v2.kicad_sch` und 12 Unterblätter, Netzliste `generator/spec.py`, PDF `validation/mux-v2-schaltplan.pdf` |
| Übernahme des Umbaus | [validation/2026-12-24-r05-r11/](../../validation/2026-12-24-r05-r11/README.md), Zwischenstand `825e9067…` |
| Übernahme der Korrektur am Paar RXC, dazu Strom, Geometrie, Wärme, ERC und Prüfungen aus dem Techtree für den Endstand | [validation/2026-12-24-rxc-abstand/](../../validation/2026-12-24-rxc-abstand/README.md) |
| Bestand der neuen Teile | [validation/2026-12-24-sourcing-r05-r11/](../../validation/2026-12-24-sourcing-r05-r11/README.md) |
| Datenblätter der neuen Teile | `datasheets/HF2150-1A-5DE.pdf`, `XT60PW-M.pdf`, `XT60PB-F.pdf`, `PESD5V0F1BL.pdf`, `SMAJ5.0A.pdf` (ganze Reihe), `UNI-ROYAL_0603WAF_1206W4F.pdf` (ganze Reihe) |
| Fertigungsdaten (Entwurf) | `.tools/layout-output/fertigung_probe12/` |
| Design-Review Elektronik | [design-review-mux-v2.md](../../produktakte/04_risiko_design/design-review-mux-v2.md), `befunde.json` |
| Geänderte Unterlagen | `README.md` (A2, A4, A6, A10), `architecture.md`, `bohrungen.md`, `Teststrategy.md` (T21, T22, T23), `test_strategy/bringup_procedure.md`, `fertigung/bestellhinweise.md` |

## Umsetzung

| ID | Vorher | Jetzt |
|---|---|---|
| R-05 | K801 G5LE-14, 8 A von 8 A | K801 Hongfa HF2150-1A-5DE, 20 A bei 30 V DC. Spule an fünf parallelen Ausgängen von U1106 (DRAIN0, 1, 2, 6, 7), K506 auf DRAIN5 |
| R-06 | R611, R711 in 1206, 0,25 W | 1210, 0,5 W |
| R-07 | LAST mit XT30, 15 A | J801 XT60PW-M (35 A), J802 XT60PB-F (20 A). Pad 1 = „−" = PGND |
| R-08 | LAN ohne ESD-Bauteil | D1201 bis D1204 PESD5V0F1BL an den Stiften der Buchse nach GND |
| R-09 | LAN_SCK 18 mm über +5V | +5V-Fläche auf L3 endet bei x = 148 mm (y 79 bis 113), darunter GND |
| R-10 | C1001 und C910 näher als 5 mm am Rand | beide versetzt |
| R-11 | D903 SMAJ5.0A | SMAJ6.0A, sperrt bis 6,0 V, Durchbruch 6,67 bis 7,37 V |

Nach der Übernahme fiel `check_pair_geometry.py` durch: LAN_RXC_P lief auf 0,79 mm mit 0,56 mm Abstand neben LAN_RXC_N. C1206 und RXC_P sind deshalb um 0,06 und 0,07 mm nach links gerückt, die Fläche `GND_F` ist neu gefüllt. Die Prüfung läuft jetzt in `generator/pflicht.sh` mit.

## Prüffragen

| Nr. | Frage |
|---|---|
| Q1 | Ist jeder der sieben Befunde R-05 bis R-11 im Schaltplan und auf der Platine behoben? Mit Beleg je Befund. |
| Q2 | Stimmen Pinbelegung, Lochbild, Bohrung und Polung der neuen Footprints (HF2150, XT60PW-M, XT60PB-F, PESD5V0F1BL, 1210) mit dem Datenblatt überein? |
| Q3 | Sind die Auflagen aus REVIEW-SCH-02 umgesetzt? |
| Q4 | Trägt der Lastpfad 8 A mit den neuen Teilen? `pdn.txt` unabhängig nachrechnen. |
| Q5 | Hat der Umbau etwas verschlechtert: LAN, 5-V-Verteilung, Masse, Messzugang, Bestückungsdruck, Abstände der hohen Teile? |
| Q6 | Passen Fertigungsdaten und Unterlagen zur neuen Platine? |
| Q7 | F-29 (Datenblätter): 98 von 100 Bauteiltypen haben ein Datenblatt. Ist der Befund geschlossen? |
| Q8 | Ist das Review bestanden? |

## Bekannte Punkte

Der Prüfer nimmt sie an oder lehnt sie ab.

| Nr. | Punkt | Begründung |
|---|---|---|
| P1 | Die Prüfung meldet eine schlechtere Bezugsfläche bei LAN_RX_P | Die Lücke ist 3,81 mm lang, vorher 3,86 mm. Ursache ist wie bisher die Freistellung des Schirmpins 8 (Runde 2, Q1) |
| P2 | Das Via von LAN_SCK bei (162, 95) hat kein GND-Via im Umkreis von 1 mm, die nächsten sind 3 bis 5 mm entfernt | Kein Platz. SPI, kein Taktnetz mit Abstrahlproblem in `emc.json` |
| P3 | K801 hat einen Kontakt mit Cadmium | RoHS-Ausnahme für elektrische Kontakte, steht in R-12. Die Platine ist für das eigene Labor |
| P4 | K801 hat bei JLCPCB keine gleichwertige Zweitquelle, Bestand 804 | Für 2 Platinen genug. Prüfung am Bestelltag steht in den Bestellhinweisen |
| P5 | `check_fabrication.py` aus dem Techtree endet mit „fail" | Alle 75 Meldungen betreffen Drehkorrekturen ohne `jlc_rotations.json`. Die Quellen stehen bei uns in `fertigung/drehkorrekturen.csv`. Dateien und Lage sind ohne Befund |
| P6 | `check_silk_plot.py` nennt 7 Referenzen, die näher an einem fremden Teil stehen, und Druck ab 0,128 mm an Lötstopp-Öffnungen | Grenze 0,10 mm eingehalten. Die Referenzen waren in Runde 5 schon so |
| P7 | `check_pair_geometry.py`: LAN_RXC liegt auf 0,79 mm mit 0,29 mm statt 0,15 mm Abstand, 69 % der Länge ungekoppelt | Prüfung bestanden, nur Hinweis. Beide Leitungen sind 6,5 mm lang und laufen zwischen W5500 und C1206/C1207 |
| P8 | Neuer Hinweis `short_pad_exit` an C1206 Pad 1: +3V3_LAN knickt 0,06 mm neben dem Pad ab | Kondensator an der Versorgung, ohne Wirkung |

## Ergebnis

**Runde 6 nicht bestanden** (Fable, 24.12.2026). Der Umbau R-05 bis R-11 ist richtig ausgeführt, alle sieben Befunde sind behoben. Nichts ist blockierend oder wichtig. Zwei Befunde „klein" sind offen: F-44 (Minuszeichen an J802 als senkrechter Strich gedruckt) und F-45 (Abweichung von T6 fehlt im README). Dazu 7 Hinweise (F-46 bis F-52). F-29 ist geschlossen, P1 bis P8 sind angenommen.

Zwei Angaben oben sind ungenau: Bei R-09 liefen LAN_MISO und LAN_CS_N über +5V, LAN_SCK nur neben der Kante (F-47). Zu P2 nennt die Prüfung vier Vias ohne nahes GND-Via, nicht eines (F-52).

Weiter mit [REVIEW-FINAL-07](REVIEW-FINAL-07.md).
