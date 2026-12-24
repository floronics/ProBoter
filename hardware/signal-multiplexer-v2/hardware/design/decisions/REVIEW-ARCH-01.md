# REVIEW-ARCH-01: Ist die Architektur von mux-v2 tragfähig, bevor der Schaltplan entsteht?

## Aufgabe für Fable

Entscheide die Fragen F1 bis F6 oder stelle Rückfragen. Lies die Dateien selbst. Ändere keine Entwurfsdatei. Braucht eine Option die Zustimmung des Nutzers (Anforderungen, Kosten, Umriss, Risiko), gib eine Empfehlung statt einer Entscheidung. Suche aktiv nach Fehlern in der Schaltung: Jeder Fehler, der erst im Layout auffällt, ist teuer.

## Kontext

- Projekt mux-v2, Phase 0 → 1. Noch kein Schaltplan, kein Board.
- Harte Vorgaben: `../../konzept.md` (MUSS), feste Regeln des Techtrees (JLCPCB, Seriennummer, GND-Bohrungen, Messungen von B.Cu).
- Weiche Ziele, nach Gewicht: Prüfling und Messgerät nicht beschädigen, Messgenauigkeit, einfache Inbetriebnahme, Fläche, Kosten.

## Fragen

| Nr. | Frage | Vorschlag |
|---|---|---|
| F1 | Ist die Schaltung in `design/architecture.md` richtig und vollständig gegen E1–E12, M1–M10, D1–D6, S1–S10? | siehe Datei |
| F2 | Sind die Abweichungen A1 bis A4 in `README.md` vertretbar? | ja |
| F3 | Lagenaufteilung | L1 Bauteile und 50 Ω, L2 GND/PGND, L3 VCOIL, +5V, langsame Signale, L4 Signale, GND, Testpunkte |
| F4 | Umriss (Entscheidung bei Luis) | Option B |
| F5 | Einordnung in `produktakte/einordnung.md` als Entwurf für Gate 0 ausreichend? | ja, Bestätigung durch Luis bleibt offen |
| F6 | Standardfreigabe für die Phasen 1 bis 5: lokale Commits je angenommenem Paket auf Branch `claude/mux-v2`, ohne Umschalten des Arbeitsverzeichnisses, ohne Push | ja |

## Optionen für F4

Summe der Bauteilhöfe aus den KiCad-Footprints: 152 cm² (Schätzung vor dem Schaltplan).

| Option | Maß | Belegung | Vorteile | Nachteile |
|---|---|---|---|---|
| A | 160 × 100 mm, einseitig | 95 % | Zielmaß L6 | nicht routbar |
| A2 | 160 × 100 mm, beidseitig bestückt | etwa 80 % je nach Aufteilung | Zielmaß L6 | Relais, Buchsen und Module bestimmen die Fläche, zweite Bestückungsseite kostet, verletzt T5 und erschwert Messungen von unten |
| B | bis 200 × 140 mm, einseitig, endgültig nach der Grobanordnung | 54 % bei 200 × 140 | Reserve für 50-Ω-Leitungen, 8-A-Flächen und 3 mm Zonenabstand | größerer Halter, teurere Leiterplatte |
| C | 200 × 120 mm, einseitig | 63 % | kleiner als B | Leistungszone (55 mm) + Signalzone (75 mm) + Treiber (12 mm) sind zusammen höher als 120 mm |

## Schon verworfen

- Fotovoltaischer Gate-Treiber: etwa 20 µA laden 140 nC erst in Millisekunden, M6 verlangt 10 bis 100 µs.
- P-Kanal-High-Side: zu wenig Gate-Spannung bei Prüflingen mit 1 bis 5 V.
- Bidirektionale TVS am Generator: mehrere 100 pF, E8 erlaubt 20 pF.
- Zurücksetzen des Überstrom-Speichers über einen statischen Pegel: ein hängender Ausgang würde den Schutz abschalten.

## Dateien

- `../../konzept.md`, `README.md`, `design/architecture.md`, `produktakte/einordnung.md`
- `datasheets/`: G6K-2F-Y, G5LE-14, INA240, TPIC6B595, BSP149H6327, ES1JW, OPA2365AIDR, IRFS7537, URB2405YMD-20WR3_DEXU, B0512S-1WR3_EVISUN, W5500, HR911105A, MCP3208, SN74LVC1G3157, 74HC74D, LM393DR2G, LTV-817S-TA1-C

## Antwortformat

Je Frage: **Status** (decided | recommended | questions), **Wahl**, **Begründung** mit Beleg, **Prüfbedingungen**, **Sicherheit** (high | medium | low). Zu F1 zusätzlich eine Liste der gefundenen Fehler: Nr., Schwere (blockierend, wichtig, klein), Befund, Beleg oder Rechnung, konkrete Änderung.

## Ergebnis (Fable, 23.12.2026)

| Frage | Status | Ergebnis |
|---|---|---|
| F1 | decided | Konzept trägt, 22 Befunde. Umsetzung siehe Tabelle unten |
| F2 | decided | A1 bis A4 vertretbar. Bedingungen: W5500 nach WIZnet-Referenz, 3V3-Strom unter 300 mA, Bauhöhe der XT30UPB-F im Halter prüfen |
| F3 | decided | Lagen wie vorgeschlagen, Bedingungen stehen in `design/architecture.md` |
| F4 | recommended | Option B, höchstens 200 × 140 mm. **Entscheidung bei Luis offen** |
| F5 | decided | Entwurf reicht für Gate 0, vier Ergänzungen. Annahme „kein Inverkehrbringen" bei Luis offen |
| F6 | recommended | Commits auf `claude/mux-v2` nur mit Zustimmung von Luis. **Offen, bis dahin kein Commit** |

| Nr. | Befund | Umsetzung |
|---|---|---|
| 1 | Gate-Teiler | Ableitwiderstand liegt am Treiberknoten vor dem Gate-Widerstand, volle Gate-Spannung (SPICE 11,6 V) |
| 2 | ADC-Abgriff | hinter K5, Klemme an +3V3, 10 kΩ in 1206 |
| 3 | Freilauf K_BYP | 1N4148W + Zener 15 V |
| 4, 5 | Schutzlogik | 3,3 V, Rücksetzeingang vorrangig, Freigabe per Flanke, 10 µs Filter |
| 6 | Spulenspannung G5LE | sechster TPIC6B595, je 2 Ausgänge parallel |
| 7 | Wiederanlauf nach Not-Halt | Speicher U1006 mit Q1002 |
| 8 | Gate hochohmig | MMBT3906 mit Diode, SPICE in `validation/2026-12-23-spice/` |
| 9 | DMM-Abgriffe | je 1 kΩ |
| 10 | Generator-Klemme | SMCJ12A, Klemme auf der Buchsenseite des PTC, Kapazität am Muster messen |
| 11 | ADC-Filter | 11 kΩ und 10 nF, BAV199 |
| 12 | VTEST-Umschaltung | zweiter 1G3157, Pull-downs |
| 13 | Sicherungen | je Pfad festgelegt (A6) |
| 14, 17, 18, 21, 22 | Grenzen und Firmware | in `design/architecture.md` dokumentiert |
| 15 | 24-V-Schutz | SMBJ28A |
| 16 | Lücken | DUT-GND, 49,9 Ω, LEDs, Reset, Testpunkte sind im Schaltplan |
| 19 | Rückspeisung | 74AHCT125, Pull-downs 4,7 kΩ |
| 20 | K_LOGND | PTC 0,5 A |
