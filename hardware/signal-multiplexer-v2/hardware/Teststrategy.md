# Teststrategie mux-v2

Stand 24.12.2026. Grundlage sind die Abnahmetabelle und die Anforderungen in [../konzept.md](../konzept.md). Noch ist nichts gemessen.

## Prüfziele

| Test | Anforderung | Messung | Kriterium | Zugang |
|---|---|---|---|---|
| T01 | S8 | 5-V-Schiene und Restwelligkeit bei 22, 24 und 28 V Eingang | 4,9 bis 5,1 V, höchstens 100 mV Spitze-Spitze | TP902 gegen TP904 |
| T02 | S3 | Einschalten und Reset ohne Rechner | kein Relais zieht an, alle Prüfspitzen über 100 MΩ getrennt | TP1002, Buchsen |
| T03 | S6 | Not-Halt bei laufender und bei angehaltener Firmware | VCOIL unter 0,5 V, alle Relais aus, beide Schalter gesperrt, nach dem Lösen zieht nichts an | TP903, TP1010, TP602, TP702 |
| T04 | S4 | Registerkette schreiben und zurücklesen | 48 von 48 Bit gleich, 1000 Durchläufe | TP1003 bis TP1005 |
| T05 | S5, S11 | Netzwerkkabel ziehen | nach 10 s alle Ausgänge aus | TP1002 |
| T06 | K2, E2 | Verriegelung | kein Befehl verbindet eine Prüfspitze mit zwei Geräten | Buchsen |
| T07 | E3 | Widerstand Prüfspitze bis DMM-Klemme, 4-Leiter | höchstens 0,5 Ω | Buchsen, J501 |
| T08 | D1 bis D4, D6 | Durchgangstest mit 0, 10, 100 Ω und Siliziumdiode, warm und kalt | 0 und 10 Ω sicher getrennt, Diode gilt als offen | TP501, TP101 bis TP401 |
| T09 | D5 | ±30 V an jeder Prüfspitze im Zustand DIG, 1 min | Strom unter 20 mA, kein Schaden, gerechnet höchstens 18,8 mA. Zuerst im warmen Zustand messen (Befund SCH-7) | TP101 bis TP401 |
| T10 | M1, M8 | 1 A und 5 A am 10-mΩ-Shunt | 0,2 V je A, Abweichung höchstens 3 % | TP604, TP704 |
| T11 | M3, M4 | Ruhestrom 10 µA über einen Widerstand | Abweichung höchstens 1,5 µA | J501 |
| T12 | M5 | Laststufe 2 A bei offener Überbrückung | Überbrückung schließt ohne Firmware, 10-Ω-Shunt bleibt heil | TP1007, TP1008, TP1011, TP1012 |
| T13 | M6 | Einschaltzeit und Gate-Spannung für drei Jumperstellungen | 10 bis 100 µs, Gate 10 bis 13 V über Source | TP602 gegen TP601, TP702 gegen TP701 |
| T14 | M9 | Spannungsabfall PSU-A bei 5 A | höchstens 1,3 V | Stecker |
| T15 | L5 | Leistungspfad LAST 8 A, 30 min | höchstens 20 K an den Leiterbahnen | Wärmebild von unten |
| T16 | L2 | Pfad Prüfspitze zu Oszilloskop mit 50-Ω-Quelle | −3 dB nicht unter 70 MHz | Buchsen |
| T17 | M10 | Vorverstärker, Verstärkung und Bandbreite | 40 dB ± 1 dB, mindestens 1 MHz | TP502, TP503, TP506 |
| T18 | E8 | Generator ±10 V Leerlauf, 1 MHz | keine Begrenzung sichtbar | Buchse J503 |
| T19 | S7, E11 | Isolation GND24, SHIELD_LAN und PGND gegen GND. SHIELD_LAN zusätzlich mit gestecktem LAN-Kabel (anderes Ende offen) und leichtem seitlichem Druck: Die Rückwand von J1201 steht knapp über abgedeckten Vias (F-49) | GND24 und Schirm über 10 MΩ, PGND 10 kΩ | TP905, TP605, TP904 |
| T21 | L5, R-05 | K801 warm wieder anziehen: 30 min bei 8 A eingeschaltet lassen, Last aus. Not-Halt-Schleife an J902 öffnen und VCOIL dort mit 4,8 V aus einem Labornetzteil speisen (0 V an TP904), K801 aus- und einschalten | zieht sofort an, Spannung an der Spule mindestens 4,6 V | TP902, TP903, Spule |
| T22 | L5 | K801 mit kleiner Last: 3,3 V und 10 mA, 100 Schaltspiele. Das Datenblatt nennt keine Mindestlast | Kontaktabfall höchstens 50 mV, kein Aussetzer | J801, J802 |
| T23 | S8 | Erwärmung des Wandlers U901: 30 min mit allen Relais, die gleichzeitig erlaubt sind, und LAN verbunden | Gehäuse höchstens 30 K über der Umgebung (gerechnet 22,5 K) | Wärmebildkamera, TP902 |
| T20 | S7, S11 | LAN-Verbindung, siehe `test_strategy/high_speed_qualification.md` | 100 MBit/s, 1 h ohne Verbindungsabbruch | TP1201, TP1202 |

## Messseite

Alle geplanten Messungen laufen von der Unterseite (B.Cu). Die Zuordnung steht in `test_strategy/testpoint_matrix.csv`. Buchsen und Klemmen haben durchkontaktierte Anschlüsse und sind ebenfalls von unten erreichbar. Keine Messung verlangt eine gewendete Platine.

## Geräte

Multimeter 6½ Stellen, Oszilloskop DS1074Z, Generator 33220A, Netzteil DP831A, Last DL3021A aus dem Laborbestand, dazu Wärmebildkamera, Isolationsmessung bis 100 MΩ, 50-Ω-Abschluss und Widerstandssatz 0,1 %.

## Sicherheit und Abbruch

- Erste Inbetriebnahme mit Strombegrenzung 200 mA am 24-V-Eingang.
- Leistungspfade zuerst bei 1 A, dann 5 A, dann 8 A.
- Sofort abschalten bei Rauch, bei mehr als 80 °C an einem Bauteil, bei Stromaufnahme über 150 % der Erwartung oder wenn ein Relais ohne Befehl anzieht.
- Vor dem ersten Anschließen an LAST die Polung des XT60-Kabels mit dem Durchgangsprüfer gegen den Aufdruck prüfen.
- Vor jedem Umstecken an PSU-A und PSU-B die 1000-µF-Kondensatoren entladen lassen (30 s) und an TP601/TP701 nachmessen.

## Freigabe

Freigabe nur, wenn T01 bis T15, T19, T21 und T23 bestanden sind. Abweichungen nimmt Luis an und trägt sie in `test_results/` ein.
