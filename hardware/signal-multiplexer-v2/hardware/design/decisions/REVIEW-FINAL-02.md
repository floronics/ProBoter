# REVIEW-FINAL-02: Sind alle Befunde aus Runde 1 behoben und keine neuen entstanden?

Prüfer: Fable, Stufe „Extra High". Das Ergebnis steht in [fehlerliste.md](../fehlerliste.md), Runde 2. Der Prüfer schreibt nur diese eine Datei. Einstufung und Bestehensregel wie in [REVIEW-FINAL-01](REVIEW-FINAL-01.md).

## Gegenstand

| Was | Datei |
|---|---|
| Platine | `mux-v2.kicad_pcb`, sha256 `6ae44d8236e46836370931c9a3cb12b387000c80ba25052100b013f274ad0097` |
| Vorige Platine | sha256 `458daf34…`, Kopie unter `.tools/layout-output/wurzel_alt/` |
| Schaltplan | `mux-v2.kicad_sch` und 12 Unterblätter, PDF `validation/mux-v2-schaltplan.pdf` |
| Eigene Regeln | `mux-v2.kicad_dru` (neu: 24 V, PGND, Schirm LAN, 50 Ω gegen Kühlflächen) |
| Änderungen mit Umfang | `validation/2026-12-24-review1-korrektur/plan.json`, `validation/2026-12-24-via-c902/plan.json` |
| Nachweise | `validation/2026-12-24-review2/` (Seriennummer, Bohrungen, Messpunkte, Paare, Geometrie, Strom, DRC, ERC, Ansichten), `validation/2026-12-24-spice/`, `validation/2026-12-24-sourcing/`, [bohrungen.md](../bohrungen.md) |
| Design-Review Elektronik | [design-review-mux-v2.md](../../produktakte/04_risiko_design/design-review-mux-v2.md), R-13 bis R-17 neu |

## Antwort auf die Befunde aus Runde 1

| ID | Umsetzung |
|---|---|
| F-01, F-02 | Eigene Footprints mit Bohrung nach Datenblatt: B0512S 1,0 mm, URB2405 1,3 mm. Alle 11 bedrahteten Bauformen geprüft, dabei auch XH-4A (1,0), XT30UPB-F (1,9) und G5LE (1,4) angepasst |
| F-03 | Vias entfernt oder versetzt, `serial_mark.json` bestanden |
| F-04 | Regelfläche „LAN-Buchse frei" ohne Füllung und Vias auf L1 und L4. DRC-Regel „Schirm LAN" 1,5 mm. C1215 direkt an der Schirmlasche. Ausnahmen siehe Q1 |
| F-05 | R102 bis R402 120 Ω, R103 bis R403 22 kΩ. SPICE mit Messzweig: 16,6 mA, warm 18,8 mA. Abweichung A8 im README |
| F-06, F-09, F-10, F-11, F-15, F-24 | Bestückungsdruck neu gesetzt mit `generator/silk_neu.py`, DRC-Abstand für Bestückungsdruck jetzt 0,1 mm. Funktionstexte 1,0 mm hoch (LED-Texte, Legenden), Strich mindestens 0,15 mm. Netznamen der Versorgungen auf der Unterseite. Referenzen bleiben 0,8 mm hoch mit 0,15 mm Strich, siehe Q2 |
| F-07, F-08 | DRC-Regeln „Trennstelle 24 V" und „PGND zu GND" mit 3 mm. Vias versetzt, H3-Leitung verlegt. Ausnahmen: C905 (1,75 mm), JP801, R802 und ihre Leitungen (0,3 mm), H3 (1,75 mm) |
| F-12 | Kupferstreifen von R606/R706 zum Ausgang, Zuleitung zu R607/R707 1,3 mm breit |
| F-13 | Als Abweichung A9 im README |
| F-14 | R1021 und R1022, 10 kΩ in Reihe zu GP26 und GP27 |
| F-16 | Kern mit εr 4,6 in der Platinendatei. `manufacturing.json` bleibt auf `routing`: Die Prüfung kennt nur `planned`, `routing` und `release`, und `release` setzt erst Luis mit Gate 6 |
| F-17 | Unverändert. Pins und Bohrung stimmen, der Körper steht 0,3 mm über die Kante |
| F-18 bis F-20 | Messung in T09 bis T11 |
| F-21 | Pflichten 2 und 5 bis 8 der Firmware in [architecture.md](../architecture.md) |
| F-22 | [Bestellhinweise](../../fertigung/bestellhinweise.md) mit Prozessrändern, Seriennummer, Impedanz, Oberfläche |
| F-23 | `validation/2026-12-24-spice/sw.txt` |

## Prüffragen

| Nr. | Frage |
|---|---|
| Q1 | `LAN_RX_P` läuft 0,41 mm neben Pin 8 (Schirm) und auf 2,6 mm Länge über dessen Freistellung auf In1. Unter der Buchse liegt auf In1 und In2 weiter GND, 1,5 mm vom Schirm entfernt. Ist das annehmbar, oder soll die Freistellung um Pin 8 auf In1 kleiner werden? |
| Q2 | Referenzen mit 0,8 mm Höhe unter der von JLCPCB genannten Grenze von 1,0 mm: Annehmbar? Begründung: Mit 1,0 mm fehlt bei der Packungsdichte für viele der Platz. Referenzen stehen auch auf F.Fab, die Funktionstexte sind 1,0 mm hoch |
| Q3 | Ist jeder Befund aus Runde 1 behoben? Je Befund die dort genannte Prüfung selbst ausführen |
| Q4 | Sind durch die Änderungen neue Fehler entstanden? Vor allem Netze, Bestückungsdruck, Abstände, Rückstrompfade und Kelvin-Abgriffe |
| Q5 | Welche Punkte aus der Liste „nicht geprüft" der Runde 1 lassen sich jetzt prüfen? |

## Ergebnis

Nicht bestanden (24.12.2026). Kein Befund „blockierend" oder „wichtig" offen, Kupfer, Netze, Bohrungen und Regeln ohne offenen Befund. Neu: F-25 bis F-27 (klein, Bestückungsdruck), F-28 und F-29 (Hinweis).

- Q1: annehmbar. Die Freistellung um Pin 8 auf In1 bleibt.
- Q2: annehmbar als Ausnahme, mit Auflage: Die Bestückungszeichnung gehört ins Fertigungspaket und in die Inbetriebnahme.

Weiter mit [REVIEW-FINAL-03](REVIEW-FINAL-03.md).
