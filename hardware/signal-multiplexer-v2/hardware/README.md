# mux-v2: Signal-Multiplexer v2 für den ProBoter

KiCad-Projekt zur Platine aus [../konzept.md](../konzept.md). Das Konzept enthält die verbindlichen Anforderungen mit ID (E, M, D, S, L) und Stufe (MUSS, SOLL). Diese Datei nennt Stand, abgeleitete Anforderungen, Abweichungen und Risiken. Plan und Entscheidungen stehen in [design/techtree-plan.md](design/techtree-plan.md), die Schaltung im Detail in [design/architecture.md](design/architecture.md).

**Stand 24.12.2026:** Phase 5 (Review) ist bestanden, Phase 6 wartet auf die Freigabe durch Luis. Schaltplan (13 Blätter) und Platine (4 Lagen, 200 × 140 mm, 425 Footprints, davon 370 bestückt) sind fertig, ERC und DRC ohne Fehler. Das Abschluss-Review durch Fable ist nach fünf Runden bestanden ([Fehlerliste](design/fehlerliste.md)). Nichts ist gemessen, nichts ist bestellt.

## Abgeleitete Anforderungen

| ID | Anforderung | Stufe | Herkunft |
|---|---|---|---|
| T1 | Bauteile, Leiterplatte und Bestückung nur von JLCPCB, Basic vor Extended, Lagerbestand über dem Bedarf für 2 bestückte Platinen | MUSS | Techtree |
| T2 | Platzhalter für die JLCPCB-Seriennummer im Bestückungsdruck | MUSS | Techtree |
| T3 | Jede Schraubbohrung ist ein GND-Pad, unter dem Schraubenkopf liegt nur GND | MUSS | Techtree, L7 |
| T4 | Alle geplanten Messungen sind von der Unterseite (B.Cu) erreichbar | MUSS | Techtree |
| T5 | Alle Bauteile sitzen auf der Oberseite, unten liegen nur Testpunkte und Lötjumper | SOLL | T4, Kosten |
| T6 | Mindestbauform 0603 | SOLL | Flächenprüfung, Nacharbeit im Labor |

## Abweichungen vom Konzept

| Nr. | Betrifft | ABWEICHUNG | Grund |
|---|---|---|---|
| A1 | S1, S7 | W5500 und RJ45-Buchse HR911105A direkt auf der Platine statt gestecktem LAN-Modul | Pinbelegung, Maße und Schirm des Moduls sind nicht veröffentlicht. Die eigene Schaltung macht S7 im Schaltplan prüfbar. |
| A2 | Leistungsrelais | G5LE-14 DC5 statt G5LE-1 DC5 | G5LE-1 DC5 hat bei JLCPCB nur 1 Stück. G5LE-14 hat gleiche Maße, Pins und Spule. |
| A3 | S8 | DEXU URB2405YMD-20WR3 (20 W) statt Traco TEL 10-2411 | Traco hat 19 Wochen Lieferzeit und ist nicht bei JLCPCB erhältlich. |
| A4 | L9 | Ausgänge mit XT30UPB-F (stehend) statt XT30PW-F (liegend) | XT30PW-F ist nicht im Katalog von JLCPCB. |
| A6 | L4 | PSU-A 6,3 A träge (24E1630A), PSU-B 2,5 A träge, LAST 12 A träge (8 A dauerhaft brauchen Reserve, Sicherungen tragen dauerhaft nur 75 %), Bauform 2410 | Bei JLCPCB erhältlich, Widerstand der 6,3-A-Sicherung passt zu M9 |
| A7 | S7, Datenblatt HR911105A | Schirm nur über 1 nF/2 kV an GND | S7 verlangt die Trennung, das Datenblatt empfiehlt den Schirm an GND |
| A8 | D1, D2 | 120 Ω statt 100 Ω in Reihe und als Abschluss, 22 kΩ statt 10 kΩ vor dem ADC | Mit 100 Ω fließen bei ±30 V bis 23,6 mA, D5 erlaubt weniger als 20 mA. Mit 120 Ω sind es höchstens 18,8 mA ([Rechnung](validation/2026-12-24-spice/README.md)). |
| A9 | L2 | Generatorleitung 0,5 mm breit, etwa 42 Ω statt 50 Ω | Die Leitung ist mit 1,1 ns bei 20 MHz elektrisch kurz. Die Breite hält den Spannungsabfall bei Prüfspitzenstrom klein. |
| A5 | L6 | Platine größer als 160 × 100 mm | Die Bauteilhöfe belegen auf 160 × 100 mm rund 95 % der Fläche. Umriss 200 × 140 mm, von Luis freigegeben am 24.12.2026. Der Halter `signal_multiplexer_holder` muss auf dieses Maß angepasst werden. |

## Risiken

| Nr. | Risiko | Maßnahme |
|---|---|---|
| R1 | Einschalten auf eine große Kapazität oder einen Kurzschluss überlastet den Halbleiterschalter | Einschaltzeit wählbar, Simulation gegen den sicheren Arbeitsbereich |
| R2 | Offene Überbrückung bei hohem Strom zerstört den 10-Ω-Shunt | Siliziumdiode parallel, Komparator mit Speicher schließt die Überbrückung ohne Firmware |
| R3 | ±30 V am Durchgangstest oder am Generator-Eingang | Strombegrenzer mit Verarmungs-MOSFETs, PTC und Klemmschaltung, Simulation |
| R4 | PGND und SGND werden versehentlich verbunden (E11) | Eigene Netze, 3 mm Abstand als DRC-Regel. Ausnahmen: JP801, R802 und ihre Leitungen (0,3 mm, dort werden die Massen verbunden) und die Schraubbohrung H3 (1,75 mm). Halter und Abstandsbolzen isolieren die GND-Bohrungen vom Maschinenrahmen. |
| R5 | Bestand einzelner Teile ist knapp (BSP149, Wandler, IRFS7537) | Zweitquelle oder Ersatztyp je Teil in der Stückliste, Bestand vor der Bestellung neu prüfen |
| R6 | Der Pico 2 H ist nicht bei JLCPCB erhältlich | Zukauf, steckt auf Buchsenleisten |
| R7 | Masse der DP831A gegen Schutzerde ist ungeklärt (offener Punkt 4 im Konzept) | Messung im Labor vor der ersten Inbetriebnahme |
