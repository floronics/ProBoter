# REVIEW-FINAL-01: Ist die Platine mux-v2 fehlerfrei und bereit für die Fertigungsdaten?

Prüfer: Fable, Stufe „Extra High". Das Ergebnis steht in [fehlerliste.md](../fehlerliste.md). Der Prüfer schreibt nur diese eine Datei. Alle anderen Dateien ändert nur der Hauptagent.

## Gegenstand

| Was | Datei |
|---|---|
| Anforderungen mit ID (E, M, D, S, L) | [konzept.md](../../../konzept.md) |
| Abweichungen und Risiken | [README.md](../../README.md) |
| Architektur, Massen, Lagen | [architecture.md](../architecture.md) |
| Schaltplan | `mux-v2.kicad_sch` und 12 Unterblätter, Netzliste `generator/spec.py`, PDF `validation/mux-v2-schaltplan.pdf` |
| Platine | `mux-v2.kicad_pcb`, sha256 `458daf343b7d079c5685a363a17e8883d55014fdda9003c4aee36398656b38c8` |
| Ansichten | `validation/2026-12-23-review/ansichten/` (beide Seiten, alle Kupferlagen, Bestückungsdruck) |
| Gruppen und Regeln je Gruppe | [design-blocks.json](../../design-blocks.json) |
| Datenblätter | `datasheets/`, Liste in [datenblaetter.csv](../datenblaetter.csv). Es fehlen unter anderem BAV199, MMBT3906, 74AHCT125, SMCJ12A, SMBJ28A, SS54, SS34, BAT54S und 0452012.MRL. Diese Werte online oder über die LCSC-Nummer nachlesen |
| Nachweise | `validation/2026-12-23-*` |
| Design-Review Elektronik | [design-review-mux-v2.md](../../produktakte/04_risiko_design/design-review-mux-v2.md) |
| Teststrategie | [Teststrategy.md](../../Teststrategy.md), `test_strategy/` |

## Prüffragen

| Nr. | Frage |
|---|---|
| R1 | Erfüllen Schaltplan und Platine jede MUSS-Anforderung? Jede Anforderung einzeln mit Beleg. |
| R2 | Stimmen Pinbelegung, Footprint und Polarität jedes kritischen Bauteils mit dem Datenblatt überein? Kritisch sind alle ICs, MOSFETs, Relais, Dioden, Elkos, Steckverbinder und der Übertrager. |
| R3 | Sind Strompfade, Via-Felder und Kontakte für 8 A (LAST), 5 A (PSU-A) und 2 A (PSU-B) ausgelegt? |
| R4 | Sind Kelvin-Anschlüsse, Masseführung und Rückströme richtig? Gibt es Leitungen über Spalten in L2, die nicht auf der Liste der Ausnahmen stehen? |
| R5 | Bleibt die Platine in jedem Einzelfehler sicher: Reset, Not-Halt, Ausfall VCOIL, hängende Firmware, ±30 V an jeder Signalbuchse? |
| R6 | Sind LAN, Quarz und die 50-Ω-Wege nach Datenblatt geführt? Ist die Erweiterung des Lagenaufbaus `validation/2026-12-23-impedanz/jlcpcb-stackup-JLC04161H-7628.json` richtig und vollständig? |
| R7 | Lässt sich die Platine bei JLCPCB fertigen, bestücken und im Labor messen? |
| R8 | Welche Angaben im Bestückungsdruck fehlen oder sind falsch (L8)? |

## Einstufung

| Schwere | Bedeutung |
|---|---|
| blockierend | Platine funktioniert nicht, ist unsicher oder verletzt eine MUSS-Anforderung |
| wichtig | Messfehler, Zuverlässigkeit oder Fertigung sind gefährdet |
| klein | Verbesserung ohne Einfluss auf Funktion und Sicherheit |
| Hinweis | Beobachtung, keine Änderung nötig |

Das Review ist bestanden, wenn kein Befund „blockierend" oder „wichtig" offen ist und jeder Befund „klein" behoben oder begründet hingenommen ist.

## Bekannte Punkte

Diese Punkte hat der Hauptagent bewusst so gelöst. Der Prüfer nimmt sie an oder lehnt sie ab.

| Nr. | Punkt | Begründung |
|---|---|---|
| P1 | `BYP_EN_A/B` laufen auf dem Weg zum Gate von Q602/Q702 über den Spalt in L2 | Statisches Signal am Gate des Relaistreibers, gehört zur Spulenansteuerung |
| P2 | Referenztexte ohne lesbaren Platz sind im Bestückungsdruck ausgeblendet | Sie stehen weiter auf F.Fab und in den Bestückungsdaten |
| P3 | Drain-Kupfer der BSP149 verteilt sich auf F.Cu und B.Cu mit Via-Feld (7,6 bis 9,5 cm² je Paar) | Auflage: mindestens 6 cm² je Paar |
| P4 | LAN-Paare teilweise ungekoppelt (RX 6,6 mm, TX 14,8 mm Gesamtlänge), Versatz bis 5,6 mm | Etwa 35 ps, bei 100BASE-TX unkritisch. Grund ist die Pinlage von W5500 und Buchse |
| P5 | Passermarken FID1 bis FID3 stehen nur auf der Platine, nicht im Schaltplan | Keine Bauteile, von Stückliste und Bestückung ausgenommen |
| P6 | Befunde R-05 bis R-11 im Design-Review Elektronik | Vorschlag: annehmen, Begründung steht dort |
| P7 | Die Restfläche auf L3 führt GND, PGND und GND24 | Kupferausgleich, Rückleiter, Wärmeverteilung |

## Ergebnis

Offen.
