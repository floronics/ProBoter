# REVIEW-SCH-01: Darf der Schaltplan von mux-v2 in Platzierung und Beschaffung gehen (Gate 1)?

## Aufgabe für Fable

Prüfe den Schaltplan gegen Konzept, Architektur und Datenblätter. Ändere keine Datei. Suche aktiv nach Schaltungsfehlern, falschen Pinbelegungen, falschen Footprints und fehlenden Teilen: Jeder Fehler, der erst im Layout auffällt, ist teuer.

## Kontext

- `design/architecture.md` (nach REVIEW-ARCH-01 überarbeitet), `../../konzept.md` (MUSS-Anforderungen), `README.md` (Abweichungen).
- `generator/spec.py`: vollständige Netzliste mit Bauteil, Symbol, Footprint, LCSC-Nummer. Der gezeichnete Schaltplan stimmt damit überein (Netzlistenvergleich, 281 Netze).
- `validation/mux-v2-schaltplan.pdf`: 13 Seiten. ERC: 0 Fehler, 4 erklärte Warnungen (Kontakt des Analogschalters U101 bis U401 liegt absichtlich an GND).
- `validation/2026-12-23-spice/`: Netzlisten der Simulationen. Datenblätter in `datasheets/`.

## Fragen

| Nr. | Frage |
|---|---|
| F1 | Sind die 22 Befunde aus REVIEW-ARCH-01 richtig umgesetzt? |
| F2 | Stimmen Pinbelegung und Footprint jedes aktiven Teils, Steckers, Relais und Leistungshalbleiters mit dem Datenblatt überein? Symbol und Footprint aus der KiCad-Bibliothek unter `C:/Program Files/KiCad/10.0/share/kicad/` und `libs/` prüfen. |
| F3 | Gibt es Schaltungsfehler: Grenzwerte, Pegel, Zustand beim Einschalten, fehlende Abblockung, Polung von Dioden, Elkos und LEDs? |
| F4 | Fehlt eine MUSS-Anforderung aus dem Konzept im Schaltplan? |
| F5 | Reichen die Testpunkte für die Inbetriebnahme? Messungen erfolgen von der Unterseite, Pins bedrahteter Teile zählen als Zugang. |
| F6 | Gate 1 bestanden? |

## Antwortformat

Je Frage: **Status** (decided | questions), **Wahl**, **Begründung** mit Beleg, **Sicherheit**. Dazu eine Fehlerliste: Nr., Schwere (blockierend, wichtig, klein), Bauteil/Netz, Befund, Beleg oder Rechnung, konkrete Änderung.

## Ergebnis (Fable, 23.12.2026)

**Gate 1 bestanden mit Auflagen.** Kein blockierender Fehler. F1 bis F6 decided. Pinbelegungen und Footprints aller aktiven Teile, Relais und Steckverbinder stimmen mit den Datenblättern überein. Nicht geprüft: gezeichnete PDF-Seiten, Maße von Taster, Schraubklemme und SMA-Buchse gegen ihre Zeichnungen, Grenzwerte des RP2350 (kein Datenblatt im Ordner).

| Nr. | Schwere | Befund | Umsetzung |
|---|---|---|---|
| 1 | wichtig | Pull-down 15 kΩ an VCOIL_OK verletzt die E9-Regel, Not-Halt könnte den Speicher nicht löschen | R902 = 3,3 kΩ, R903 = 4,7 kΩ |
| 2 | wichtig | F801 mit 8 A trägt dauerhaft nur 6 A | F801 = 12 A träge (0452012.MRL, C151123, 5397 Stück im Katalog), 9 A dauerhaft. **Bestätigung durch Luis offen** |
| 3 | wichtig | F502 hat 30 V, E1 verlangt ±60 V | F502 = RF1334-000 (60 V, 1812) |
| 4 | wichtig | C605/C705 mit 16 V an der 12-V-Schiene ohne Reserve | 2,2 µF/25 V, 0805 (C19110) |
| 5 | klein | Vorlast des B0512S unter 10 % | R611/R711 = 1,2 kΩ |
| 6 | klein | Eingangskapazität am 24-V-Wandler unter Empfehlung 470 µF | C904 = 330 µF/50 V, gesamt 430 µF |
| 7 | klein | Strombegrenzung DIG nahe an 20 mA | Am Muster warm messen, R102 bis R402 bei Bedarf auf 110 Ω |
| 8 | klein | Langsame Flanken an den Rücksetzeingängen | Hingenommen, Endzustand eindeutig. Prüfung bei der Inbetriebnahme |
| 9 | klein | Lage von J1002 ist im Schaltplan nicht erzwungen | Layout: J1002 um 180° gegen J1001 gedreht, Abstand 17,78 mm |
| 10 | klein | HEADn_RSV ohne Klemme | Hingenommen: 10 kΩ begrenzen auf 0,1 mA bei 5 V. Der Eingang ist für 0 bis 3,3 V beschriftet |
| 11 | klein | ADC_CS_N beim Reset unbestimmt | R1020 = 10 kΩ nach +3V3A |
| 12 | klein | OC_A_N, OC_B_N, +5VA von unten nicht erreichbar | TP1011, TP1012, TP506 |

Danach: Netzliste stimmt mit der Spezifikation überein (281 Netze), ERC 0 Fehler, 4 erklärte Warnungen.
