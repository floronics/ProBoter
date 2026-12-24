# REVIEW-FINAL-03: Sind die Druckfehler behoben und die Fertigungsdaten richtig?

Prüfer: Fable, Stufe „Extra High". Das Ergebnis steht in [fehlerliste.md](../fehlerliste.md), Runde 3. Der Prüfer schreibt nur diese eine Datei. Einstufung und Bestehensregel wie in [REVIEW-FINAL-01](REVIEW-FINAL-01.md).

## Gegenstand

| Was | Datei |
|---|---|
| Platine | `mux-v2.kicad_pcb`, sha256 `fe37f3d4e2f2b19701149799cd11502fb0c530a8c1b074e4dc34bd384be79bec` |
| Vorige Platine (Runde 2) | sha256 `6ae44d82…`, Kopie unter `.tools/layout-output/wurzel_alt2/` |
| Nachweise | `validation/2026-12-24-review3/`, Annahme in `validation/2026-12-24-druck-head-tp/` |
| Fertigungsdaten (Entwurf) | `.tools/layout-output/fertigung_probe2/`: Gerber, Bohrdaten, Stückliste, Bestückungsdatei, Bestückungszeichnung |

Geändert ist nur der Bestückungsdruck. Die Kupferfüllung ist unverändert übernommen. Gerber aller Kupfer-, Stopp- und Pastenlagen, Umriss und Bohrdaten sind identisch zu Runde 2 (`plot_vergleich.txt`).

## Antwort auf die Befunde aus Runde 2

| ID | Umsetzung |
|---|---|
| F-25 | Jede Zeile der HEAD-Legenden ist ein eigener Text, `line_spacing` kommt nicht mehr vor. HEAD 4 neu gesetzt. Neue Prüfung `generator/druck_check.py` vergleicht den Plot des Drucks mit den Lötstoppöffnungen. Sie fand F-25 auf der alten Platine und meldet auf der neuen 0 |
| F-26 | Ein Netzname muss um mindestens 0,8 mm näher am eigenen Testpunkt stehen als an jedem anderen. TP1201 und TP1202 neu gesetzt |
| F-27 | Jede sichtbare Referenz steht höchstens 0,35 mm neben dem eigenen Teil oder näher an ihm als an jedem fremden. 24 Referenzen verletzten das, R302 und andere sind versetzt, 16 sind zusätzlich verdeckt, darunter R102 und R202. J402 steht senkrecht an der eigenen Buchse. Die Inbetriebnahme verweist auf die Bestückungszeichnung |
| F-28 | `testpoint_matrix.csv` nennt 127 mV. Die Annahme von A8 liegt bei Luis |
| F-29 | Offen bis zur Zustimmung von Luis zum Herunterladen, vor Gate 6 |
| Auflage aus Q2 | `generator/fertigung.py` erzeugt die Bestückungszeichnung (F.Fab) und den Druck beider Seiten als PDF. Zusätzlich prüft es jetzt Schraubbohrungen, Vias in Lötpaste und den Druck im Plot |

## Prüffragen

| Nr. | Frage |
|---|---|
| Q1 | Sind F-25, F-26 und F-27 behoben? Am Gerber oder PDF prüfen, nicht im Editor |
| Q2 | Ist durch die Druckänderung ein neuer Fehler entstanden? Ganze Ober- und Unterseite ansehen, auch Polzeichen, Pin-1-Zeichen und Funktionstexte |
| Q3 | Ist das Kupfer wirklich unverändert? Eigener Vergleich der Gerber und Bohrdaten |
| Q4 | Stimmen Stückliste, Bestückungsdatei und Bohrdaten mit Platine und Schaltplan überein? Welche Teile brauchen bei JLCPCB vermutlich eine Drehkorrektur? |
| Q5 | Reicht `fertigung/bestellhinweise.md` für eine Bestellung ohne Rückfragen? |

## Ergebnis

Nicht bestanden (24.12.2026). Kein Befund „blockierend" oder „wichtig" offen. F-25 bis F-27 behoben, Kupfer unverändert, Stückliste, Bestückungsdatei und Bohrdaten stimmen mit Platine und Schaltplan überein. Neu: F-30 bis F-33 (klein), F-34 bis F-36 (Hinweis). Nur F-30 betrifft die Platine.

Weiter mit [REVIEW-FINAL-04](REVIEW-FINAL-04.md).
