# Design-Review Elektronik: mux-v2

| | |
|---|---|
| Baugruppe / KiCad-Projekt | Signal-Multiplexer v2, `mux-v2.kicad_pro` |
| Geprüfter Stand | Arbeitsstand vom 24.12.2026, nicht eingecheckt. Platine sha256 `6ae44d82…`. Die aktuelle Platine `a647fafb…` unterscheidet sich nur im Bestückungsdruck (Plotvergleich in [Runde 3](../../validation/2026-12-24-review3/plot_vergleich.txt) und [Runde 4](../../validation/2026-12-24-review4/plot_vergleich.txt)), die Analysen gelten weiter. Prüfsummen in `nachweise/ce-2026-12-24/ce_run.json`. KiCad 10.0 |
| Vorlauf | [23.12.2026](../archiv/design-review-mux-v2_2026-12-23.md), Platine `458daf34…`. Seitdem geändert: Befunde aus Runde 1 des Fable-Reviews ([Fehlerliste](../../design/fehlerliste.md)) |
| Gehört zu Produkt | ProBoter, Eigengebrauch im Labor ([Einordnung](../einordnung.md), von Luis bestätigt am 24.12.2026) |
| EMV-Klasse / T_max | A / 40 °C (von Luis bestätigt am 24.12.2026) |
| Lasten | PSU-A 8 V/5 A, PSU-B 30 V/2 A, LAST 30 V/8 A, 5-V-Schiene 1,86 A → [lastannahmen.json](../lastannahmen.json) |
| Einsatz | Labor, trocken, keine Vibration, keine Schutzlackierung (Annahme) |
| Ergebnis | Kein V-Befund offen. Die Rechnungen ersetzen keine Messung am Muster. |
| Ersteller / Gegenleser / Freigeber | Claude, 24.12.2026 / Fable, Abschluss-Review nach Runde 5 bestanden (24.12.2026) / Luis offen |

### Zugänglichkeit der Steckverbinder

| Stecker | Funktion | Zugänglich | Schutz am Pin |
|---|---|---|---|
| J101–J402 (SMA) | Prüfspitzen und Oszilloskop | berührbar (Annahme) | Kein Halbleiter direkt am Pin. In Ruhe liegt dort ein offener Relaiskontakt oder 49,9 Ω gegen GND. |
| J503 (SMA) | Generator | berührbar | Diodenbrücke mit SMCJ12A 5 bis 7 mm am Pin, PTC |
| J501 | Multimeter | berührbar | Nur Relaiskontakte, kein Halbleiter (1,5 kV Stehstoßspannung zwischen Spule und Kontakt) |
| J502 | DUT-GND | berührbar | GND |
| J103–J403 | HEAD | berührbar | 5 V über PTC; SW an TPIC6B595 mit 50-V-Klemmung; RSV über 10 kΩ mit 100 nF gegen GND |
| J601, J701, J801, J602, J702 | Leistungseingänge, Zusatz-Kondensator | berührbar | SMCJ33A, bei PSU-A und PSU-B dazu 1000 µF |
| J603, J703, J802 | Leistungsausgänge | berührbar | S10MC, Freilauf über SMCJ33A, Relaiskontakt |
| J901 | 24 V | berührbar | Sicherung, SS54, SMBJ28A |
| J902 | Not-Halt | berührbar | SMAJ5.0A (D903) und SS34 (D904) |
| J1201 | LAN | berührbar | Übertrager in der Buchse, Schirm über 1 nF/2 kV |

## Zusammenfassung

- Befunde: 17, davon V: 0, BP hoch: 3 (behoben), mittel: 5 (4 behoben, 1 akzeptiert), niedrig: 9 (2 behoben, 6 akzeptiert, 1 offen: R-12).
- Neu seit dem Vorlauf: R-13 bis R-17 aus dem Fable-Review, alle behoben.
- Simulation: 46 pass, 1 warn, 0 fail, 16 info. Die Warnung betrifft C1215, das ist der Schirmkondensator und kein Abblockkondensator.
- Offen, weil nicht aus den Dateien prüfbar:

| Offener Punkt | Wer klärt | Wodurch |
|---|---|---|
| Kapazität der Klemmschaltung am Generator (Schätzung 15 pF, E8 fordert höchstens 20 pF) | Labor | Messung am Muster |
| Masse der DP831A gegen Schutzerde | Labor | Messung vor der ersten Inbetriebnahme |

## Analysen und Simulation

| Werkzeug | Ergebnis |
|---|---|
| Schaltplananalyse | 4 Warnungen, alle geklärt (Tabelle unten) |
| `spice` (ngspice, Monte-Carlo 100) | 46 pass, 1 warn, 0 fail |
| `emc` (EU, CISPR Klasse A) | 178 Meldungen (Vorlauf 175), davon 72 „error". Keine neue Regel, 3 Meldungen mehr zu GP-001. Nach Gegenprüfung kein offener Befund mit hohem Risiko. |
| `geometry_check.py` | LAN_RX_P läuft 2,6 mm über die Freistellung des Schirmpins 8 (Folge von R-15). Das sind rund 15 ps und bei 100BASE-TX mit 3 bis 5 ns Anstiegszeit ohne Wirkung. Die übrigen LAN-Leitungen auf L1 liegen über GND, Lücken nur an Freistellungen von Stiften und Vias. GND-Via 0,8 mm neben jedem Lagenwechsel von LAN_TX_P. |
| `thermal_estimate.py` | Höchste Temperatur 74,3 °C (BSP149 im Dauerfehler ±30 V, Grenze 110 °C). Wandler U901: 61 °C Gehäuse. |
| Stromrechnung `generator/pdn.py` | Größte Erwärmung 7,7 K bei 8 A (Grenze 20 K). Weg zum Multimeter höchstens 126 mΩ Leiterbahn (Grenze 150 mΩ). |

### Eingangsfilter 24 V (S1 bis S3)

- Grenzfrequenz mit L901 = 10 µH und C904 = 330 µF: 2,8 kHz. Der Wandler schaltet mit 300 kHz, f_sw/10 wären 30 kHz.
- Kennwiderstand 0,17 Ω gegen 30 Ω Eingangswiderstand des Wandlers (18 V, 10,6 W). Das Middlebrook-Kriterium ist mit großem Abstand erfüllt. Der ESR der Elkos dämpft.

## Befunde

| ID | Checkliste | Art | Risiko | Befund | Evidenz | Maßnahme | Status |
|---|---|---|---|---|---|---|---|
| R-01 | 06, L8 | BP | hoch | Bei HEAD 2 und HEAD 3 stand „RSV" unter dem GND-Pin. Falsche Verdrahtung wäre die Folge. | Render der Oberseite | Nummerierte Pinliste je Stecker | behoben |
| R-02 | 06, L8 | BP | mittel | Klemmen ZUSATZ-C ohne Polarität und Grenzwert. Ein Elko kann verpolt angeschlossen werden. | J602, J702 | „+", „−" und „max. 30 V" ergänzt | behoben |
| R-03 | Fertigung | BP | mittel | Keine Passermarken, W5500 mit 0,5 mm Pinabstand | `pcb` FD-001 | Drei Marken FID1 bis FID3 | behoben |
| R-04 | E4, L4 | BP | niedrig | PGND-Füllung auf L3 lag 0,25 mm neben der GND-Leitung nach H3 | Sichtprüfung L3 | 3 mm Abstand | behoben |
| R-05 | E9, Z8 | BP | mittel | LAST schaltet bis 30 V/8 A, das ist die Nennlast des Relais K801 (100 %). Die Sicherung mit 12 A träge löst zwischen 8 und 12 A nicht aus. | Datenblatt G5LE-14, F801 | K801 nur stromlos schalten (Pflicht der Firmware und der Prüfsoftware), Strombegrenzung an der Last auf höchstens 8 A einstellen | akzeptiert mit Auflagen, Luis, 24.12.2026 |
| R-06 | Z5 | BP | niedrig | R611/R711 mit 0,15 W auf 0,25 W Nennleistung (61 %, Richtwert 50 %) | B0512S gibt bei kleiner Last bis 13,5 V ab | keine. Unter der Nennleistung bis 70 °C, der Wandler braucht die Vorlast (REVIEW-SCH-01) | akzeptiert, Luis, 24.12.2026 |
| R-07 | Z11 | BP | niedrig | XT30 mit 8 A von 15 A (53 %, Richtwert 50 %) | J801, J802 | keine | akzeptiert, Luis, 24.12.2026 |
| R-08 | S4 | BP | niedrig | LAN ohne eigenes ESD-Bauteil zwischen Buchse und W5500 | J1201 | keine. Entspricht der Referenzschaltung von WIZnet, der Übertrager trennt. | akzeptiert, Luis, 24.12.2026 |
| R-09 | R8 | BP | niedrig | LAN_SCK läuft 18 mm auf L4 über der 5-V-Fläche. Die Bezugsfläche wechselt von GND auf +5V. | Längenauswertung | keine. Kurze Leitung, GND-Füllung auf L4 daneben, SPI-Takt per Firmware begrenzbar | akzeptiert, Luis, 24.12.2026 |
| R-10 | Z12 | BP | niedrig | C1001 (0805) 3,0 mm und C910 (0603) 3,6 mm vom Rand | `geometry.json` | Platinen einzeln fräsen, kein V-Ritz an diesen Kanten | akzeptiert, Luis, 24.12.2026 |
| R-11 | Z7 | BP | niedrig | D903 (SMAJ5.0A) sperrt bis 5,0 V, die Schiene erreicht 5,1 V | Wandler ±2 % | keine. Durchbruch erst ab 6,4 V, nur etwas mehr Sperrstrom | akzeptiert, Luis, 24.12.2026 |
| R-13 | Fertigung | BP | hoch | Fünf bedrahtete Bauformen mit zu kleiner oder grenzwertiger Bohrung (B0512S 0,7 statt 1,0 mm) | F-01, F-02, [bohrungen.md](../../design/bohrungen.md) | Eigene Footprints nach Datenblatt | behoben |
| R-14 | Fertigung | BP | hoch | 8 Vias im Feld für die Seriennummer | F-03, `serial_mark.json` | Vias entfernt, Prüfung läuft jetzt vor jeder Annahme (`generator/pflicht.sh`) | behoben |
| R-15 | S7, E8 | BP | mittel | GND-Kupfer unter dem Blechgehäuse der LAN-Buchse, Schirm nur 0,15 mm neben GND | F-04 | Kein Kupfer auf L1 und L4 unter der Buchse, 1,5 mm Abstand als DRC-Regel | behoben |
| R-16 | E9 | BP | mittel | Strom im Durchgangstest bei ±30 V bis 23,6 mA, erlaubt sind weniger als 20 mA (D5) | F-05, [SPICE](../../validation/2026-12-24-spice/README.md) | 120 Ω und 22 kΩ, höchstens 18,8 mA | behoben |
| R-17 | E4 | BP | niedrig | 3 mm Abstand für 24 V und PGND stand nur in der Beschreibung, nicht als DRC-Regel. Vias lagen bis 0,4 mm an fremder Masse. | F-07, F-08 | DRC-Regeln ergänzt, Vias versetzt | behoben |
| R-12 | M2–M5 | BP | niedrig | RoHS-Status für 14 von 96 Teilenummern unbekannt. 67 sind laut DigiKey oder Mouser konform, 27 davon mit Ausnahme. Bei 15 steht RoHS nur im Datenblatt des Herstellers. | [bauteile.md](../material/bauteile.md). Abfrage am 24.12.2026, nur Treffer mit gleichem Hersteller. Die Fassung davor zählte auch fremde Hersteller, der Widerspruch beim 0603B103K500NT entfällt damit | Unbekannte Teile bei Bedarf über Herstellerangaben belegen. Für den Eigengebrauch nicht sperrend | offen |

### Verworfene oder herabgestufte Meldungen der Werkzeuge

| Regel | Meldung | Entscheidung | Begründung |
|---|---|---|---|
| `emc` GP-001 | 122 Netze mit Lücke in der Bezugsfläche | verworfen | Das Werkzeug zählt nur GND. Leitungen auf L4 liegen über VCOIL, +5V oder GND auf L3. Kein 50-Ω-Netz läuft über eine Lücke in L2. LAN_RX_P siehe oben (`geometry.json`, eigene Prüfung). |
| `emc` IO-001 | 10 Stecker ohne EMV-Filter | herabgestuft | Messleitungen dürfen nicht gefiltert werden, sie brauchen 70 MHz Bandbreite. Der Schutz je Stecker steht oben. |
| `emc` RP-001 | Rückleiter-Via fehlt an Lagenwechseln | verworfen | Betrifft Gleichstrom- und Relaisleitungen. LAN hat Vias, die 50-Ω-Netze wechseln die Lage nicht. |
| `emc` GP-004, GP-005 | geringe Füllung, 4 Massen | verworfen | Getrennte Massen sind gefordert (E11, S7, S8). |
| `emc` CK-003, ES-001 | LAN_SCK nahe J1002, D903 weit von J1002 | verworfen | J1002 ist die Buchsenleiste des Pico, kein Anschluss nach außen. |
| `cross` EG-001 | ungeschützte Pins an J1201, J501, J602, J702 | herabgestuft | siehe Tabelle der Stecker, R-08 |
| `pcb` PM-002 | 20 Stecker am oder über dem Rand | verworfen | Randstecker, gewollt |
| `pcb` CC-002 | LAN_XO 0,15 mm schmal | verworfen | 2 mm am Quarz, ohne nennenswerten Strom |
| `spice` Quarz | +716 ppm | verworfen | Generisches Modell. Der Quarz braucht 12 pF. 2 × 18 pF und 3 bis 4 pF Streukapazität ergeben 12 bis 13 pF. |
| `spice` protection_device | D902 an 3,3 V | nicht als Beleg verwendet | Das Werkzeug nimmt eine falsche Spannung an. SMBJ28A sperrt bis 28 V, die Schiene hat 24 V. |

## Checklisten-Abdeckung

| Checkliste | Geprüft | Nicht anwendbar | Offen |
|---|---|---|---|
| 02 EMV | B1, B2, S1–S4, S6, P5, P6, R1–R8 | S5, P1, P2 (Wandler sind fertige Module) | B4 am Muster |
| 03 Sicherheit | E1–E6, E8, E9 | – | E7: Material UL 94 V-0 in die Bestellung |
| 04 Funk | – | kein Funkmodul | – |
| 05 RoHS/REACH | M1 | M6, M8, M10 (Eigengebrauch) | M2–M5, M7: Teilergebnis, siehe R-12, M9: bleifreie Oberfläche in die Bestellung |
| 06 Kennzeichnung | Bestückungsdruck, Seriennummernfeld | CE-Zeichen (kein Inverkehrbringen) | – |
| 07 Derating | Z1, Z4–Z12, Z16–Z21 | Z2, Z3 (keine Tantal-Kondensatoren), Z13–Z15 (Labor) | – |
