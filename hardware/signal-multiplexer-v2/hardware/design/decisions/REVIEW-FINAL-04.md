# REVIEW-FINAL-04: Sind F-30 bis F-36 behoben?

Prüfer: Fable, Stufe „Extra High". Das Ergebnis steht in [fehlerliste.md](../fehlerliste.md), Runde 4. Der Prüfer schreibt nur diese eine Datei. Einstufung und Bestehensregel wie in [REVIEW-FINAL-01](REVIEW-FINAL-01.md).

## Gegenstand

| Was | Datei |
|---|---|
| Platine | `mux-v2.kicad_pcb`, sha256 `a647fafbca490d41fd8f8d7eed70837c854b78a813022a2d240c3dc0a2f5edf3` |
| Vorige Platine (Runde 3) | sha256 `fe37f3d4…`, Kopie unter `.tools/layout-output/wurzel_alt3/` |
| Nachweise | `validation/2026-12-24-review4/`, Annahme in `validation/2026-12-24-druck-3v3a/` |
| Fertigungsdaten (Entwurf) | `.tools/layout-output/fertigung_probe6/` |

Auf der Platine haben sich nur sechs Texte und das Schriftfeld geändert: Netzname „+3V3A" sowie die Referenzen C202, C203, R107, R801 und R1208. Die Kupferfüllung ist unverändert übernommen.

## Antwort auf die Befunde aus Runde 3

| ID | Umsetzung |
|---|---|
| F-30 | „+3V3A" steht jetzt über TP504. Neue Regel: Ein Netzname hält 1,2 mm Abstand zu jeder fremden Testpunkt-Referenz |
| F-31 | `generator/druck_check.py` liest die Gerber von Druck und Lötstopp selbst (`generator/gerber.py`, bricht bei unbekannten Befehlen ab) und misst Überdeckung und Abstand. Auf der Platine aus Runde 2 meldet es C1104 mit 0,015 und 0,008 mm² bei einer Schwelle von 0,000001 mm² |
| F-32 | `generator/zeichnung.py`: F.Fab ohne Pads und Werte, 379 Referenzen im eigenen Umriss, Punkt an Pin 1, A3, automatisch auf das Blatt angepasst (etwa 1,6:1), schwarz auf weiß. Texte sind Flächen und hängen nicht vom Betrachter ab. Das Skript bricht ab, wenn ein Teil keine freie Referenz hat |
| F-33 | Lage ist die Mitte der Pads, geändert bei den 30 genannten Teilen. Drehkorrekturen stehen in [drehkorrekturen.csv](../../fertigung/drehkorrekturen.csv) mit Stand und Beleg. `mux-v2_drehpruefung.csv` nennt für 160 Teile die Soll-Lage von Pin 1, Netz und Winkel. Ablauf in den Bestellhinweisen |
| F-34 | [Bestellhinweise](../../fertigung/bestellhinweise.md) um Dateiliste, Farben, Via-Abdeckung, Oberfläche, LAN_TX_P auf L4 und den Ablauf der Drehprüfung ergänzt |
| F-35 | Archiv ohne Bohrpläne und Job-Datei, Revision A im Schriftfeld |
| F-36 | C203 und R1208 versetzt. Neue Regel: 0,6 mm Abstand in einer Zeile zu Funktionstexten, 0,4 mm zu anderen Referenzen |
| F-29 | Offen, Luis muss dem Herunterladen zustimmen |

Zur Drehlage: Für SOT-23 gibt es einen Beleg. In der Bibliothek von EasyEDA/JLCPCB liegen bei C408389 und C20917 Pin 1 und 2 rechts und Pin 3 links, in KiCad umgekehrt. Das ergibt 180°. Eine Abfrage weiterer Teile hat der Server abgelehnt (403), sie wurde nicht wiederholt.

## Prüffragen

| Nr. | Frage |
|---|---|
| Q1 | Sind F-30 bis F-36 behoben? |
| Q2 | Ist in der Bestückungszeichnung jedes bestückte Teil eindeutig zu finden, auch R102, R202 und R402? |
| Q3 | Stimmen Lage und Winkel der Bestückungsdatei mit Platine und Korrekturtabelle überein? Stimmt die Soll-Lage von Pin 1 in der Prüfliste? |
| Q4 | Liest `generator/gerber.py` alle Objekte richtig? |
| Q5 | Ist die Platine bereit für die Freigabe durch Luis (Gate 6)? Was bleibt für Luis zu entscheiden oder zu prüfen? |

## Ergebnis

Nicht bestanden (24.12.2026), wegen eines Befunds „klein". An Platine, Gerber, Bohrdaten, Stückliste und Bestückungsdatei ist nichts offen. F-30 bis F-36 sind behoben. Neu: F-41 (klein, in der Prüfliste fehlt die Soll-Lage der 9 SMA-Buchsen) und F-37 bis F-40 (Hinweise zu Zeichnung, Belegen und Generator).

Weiter mit [REVIEW-FINAL-05](REVIEW-FINAL-05.md).
