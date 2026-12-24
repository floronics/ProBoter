# Design-Review Elektronik: mux-v2

| | |
|---|---|
| Baugruppe / KiCad-Projekt | Signal-Multiplexer v2, `mux-v2.kicad_pro` |
| Geprüfter Stand | Arbeitsstand vom 23.12.2026, nicht eingecheckt. Prüfsummen von Schaltplan und Platine in `nachweise/ce-2026-12-23/ce_run.json`. KiCad 10.0 |
| Vorlauf | erster Lauf |
| Gehört zu Produkt | ProBoter, Eigengebrauch im Labor ([Einordnung](../einordnung.md), Annahme) |
| EMV-Klasse / T_max | A / 40 °C (**vorläufig**, von Luis zu bestätigen) |
| Lasten | PSU-A 8 V/5 A, PSU-B 30 V/2 A, LAST 30 V/8 A, 5-V-Schiene 1,86 A → [lastannahmen.json](../lastannahmen.json) |
| Einsatz | Labor, trocken, keine Vibration, keine Schutzlackierung (Annahme) |
| Ergebnis | Kein V-Befund offen. Die Rechnungen ersetzen keine Messung am Muster. |
| Ersteller / Gegenleser / Freigeber | Claude, 23.12.2026 / Fable-Review offen / Luis offen |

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

- Befunde: 12, davon V: 0, BP hoch: 1 (behoben), mittel: 3 (2 behoben, 1 offen), niedrig: 8 (1 behoben, 6 zur Annahme vorgeschlagen, 1 offen).
- Simulation: 46 pass, 1 warn, 0 fail, 16 info. Die Warnung betrifft C1215, das ist der Schirmkondensator und kein Abblockkondensator.
- Offen, weil nicht aus den Dateien prüfbar:

| Offener Punkt | Wer klärt | Wodurch |
|---|---|---|
| EMV-Klasse, T_max, „nur Eigengebrauch" | Luis | Bestätigung |
| Kapazität der Klemmschaltung am Generator (Schätzung 15 pF, E8 fordert höchstens 20 pF) | Labor | Messung am Muster |
| Masse der DP831A gegen Schutzerde | Labor | Messung vor der ersten Inbetriebnahme |

## Analysen und Simulation

| Werkzeug | Ergebnis |
|---|---|
| Schaltplananalyse | 4 Warnungen, alle geklärt (Tabelle unten) |
| `spice` (ngspice, Monte-Carlo 100) | 46 pass, 1 warn, 0 fail |
| `emc` (EU, CISPR Klasse A) | 175 Meldungen, davon 69 „error". Nach Gegenprüfung kein offener Befund mit hohem Risiko. |
| `geometry_check.py` | Alle LAN-Leitungen auf L1 liegen über GND. Lücken von 0,2 bis 0,63 mm nur an Freistellungen von Stiften und Vias. GND-Via 0,8 mm neben jedem Lagenwechsel von LAN_TX_P. |
| `thermal_estimate.py` | Höchste Temperatur 77,8 °C (BSP149 im Dauerfehler ±30 V, Grenze 110 °C). Wandler U901: 61 °C Gehäuse. |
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
| R-05 | E9, Z8 | BP | mittel | LAST schaltet bis 30 V/8 A, das ist die Nennlast des Relais K801 (100 %). Die Sicherung mit 12 A träge löst zwischen 8 und 12 A nicht aus. | Datenblatt G5LE-14, F801 | K801 nur stromlos schalten (Pflicht der Firmware und der Prüfsoftware), Strombegrenzung an der Last einstellen | offen, Entscheidung Luis |
| R-06 | Z5 | BP | niedrig | R611/R711 mit 0,15 W auf 0,25 W Nennleistung (61 %, Richtwert 50 %) | B0512S gibt bei kleiner Last bis 13,5 V ab | keine. Unter der Nennleistung bis 70 °C, der Wandler braucht die Vorlast (REVIEW-SCH-01) | Annahme vorgeschlagen |
| R-07 | Z11 | BP | niedrig | XT30 mit 8 A von 15 A (53 %, Richtwert 50 %) | J801, J802 | keine | Annahme vorgeschlagen |
| R-08 | S4 | BP | niedrig | LAN ohne eigenes ESD-Bauteil zwischen Buchse und W5500 | J1201 | keine. Entspricht der Referenzschaltung von WIZnet, der Übertrager trennt. | Annahme vorgeschlagen |
| R-09 | R8 | BP | niedrig | LAN_SCK läuft 18 mm auf L4 über der 5-V-Fläche. Die Bezugsfläche wechselt von GND auf +5V. | Längenauswertung | keine. Kurze Leitung, GND-Füllung auf L4 daneben, SPI-Takt per Firmware begrenzbar | Annahme vorgeschlagen |
| R-10 | Z12 | BP | niedrig | C1001 (0805) 3,0 mm und C910 (0603) 3,6 mm vom Rand | `geometry.json` | Platinen einzeln fräsen, kein V-Ritz an diesen Kanten | Annahme vorgeschlagen |
| R-11 | Z7 | BP | niedrig | D903 (SMAJ5.0A) sperrt bis 5,0 V, die Schiene erreicht 5,1 V | Wandler ±2 % | keine. Durchbruch erst ab 6,4 V, nur etwas mehr Sperrstrom | Annahme vorgeschlagen |
| R-12 | M2–M5 | BP | niedrig | RoHS-Status für 54 von 95 Teilenummern unbekannt. 41 sind laut DigiKey konform, keine ist als nicht konform gemeldet. | [bauteile.md](../material/bauteile.md). LCSC antwortete nicht, Mouser lehnte den Schlüssel ab. | Abfrage wiederholen, sobald beide Quellen antworten. Für den Eigengebrauch nicht sperrend | offen |

### Verworfene oder herabgestufte Meldungen der Werkzeuge

| Regel | Meldung | Entscheidung | Begründung |
|---|---|---|---|
| `emc` GP-001 | 120 Netze mit Lücke in der Bezugsfläche | verworfen | Das Werkzeug zählt nur GND. Leitungen auf L4 liegen über VCOIL, +5V oder GND auf L3. Kein 50-Ω- und kein LAN-Netz läuft über eine Lücke in L2 (`geometry.json`, eigene Prüfung). |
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
| 06 Kennzeichnung | Bestückungsdruck, Seriennummernfeld | CE-Zeichen (kein Inverkehrbringen, Annahme) | – |
| 07 Derating | Z1, Z4–Z12, Z16–Z21 | Z2, Z3 (keine Tantal-Kondensatoren), Z13–Z15 (Labor) | – |
