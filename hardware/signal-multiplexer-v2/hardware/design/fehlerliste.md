# Fehlerliste mux-v2, Runde 5

| Feld | Wert |
|---|---|
| Prüfer | Fable (unabhängiges Abschluss-Review nach REVIEW-FINAL-01 bis -05) |
| Datum | 2026-12-24 (Runde 1: 2026-12-23, Runden 2 bis 5: 2026-12-24) |
| Platine | `mux-v2.kicad_pcb`, sha256 `a647fafbca490d41fd8f8d7eed70837c854b78a813022a2d240c3dc0a2f5edf3` (selbst berechnet, stimmt mit dem Prüfauftrag überein). Dieselbe Datei wie in Runde 4 |
| Fertigungsdaten | Entwurf `.tools/layout-output/fertigung_probe9/`. Alle 27 Prüfsummen aus `pruefsummen.csv` nachgerechnet, 0 Abweichungen. Das Archiv enthält 13 Dateien (11 Lagen, 2 Bohrdateien), jede bytegleich mit der Datei im Ordner `gerber/`. Der Entwurf aus Runde 4 liegt unter `fertigung_probe6/` |
| Runde | 5 |
| Gesamturteil | **bestanden**: Kein Befund „blockierend“, „wichtig“ oder „klein“ ist offen. F-41 ist behoben, F-37 bis F-40 sind umgesetzt. Hingenommen mit Grund bleiben F-13 und die Referenzhöhe aus F-24. Neu sind 2 Hinweise, F-42 und F-43, beide ohne nötige Änderung. Nicht belegt bleibt die Drehlage der Teile bei JLCPCB: Pflichtprüfung in der Vorschau vor der Bestellung (Bestellhinweise Punkt 1, Liste 2.3 Zeile 1 und 2) |

Koordinaten in mm relativ zur Platinenecke oben links (KiCad-Koordinate minus 40/30).

Stand: Die Platine ist dieselbe Datei wie in Runde 4. Gerber, Bohrdaten, Stückliste und Bestückungsdatei des neuen Entwurfs sind inhaltlich gleich mit Runde 4 (eigener Vergleich). Geändert sind die Prüfliste, die Zeichnung mit den zwei Druckansichten, die Bestellhinweise, die Tabelle der Drehkorrekturen mit ihrem Beleg und vier Skripte. Platine und Paket haben keinen offenen Befund.

Die Drehlage bei JLCPCB lässt sich ohne die Vorschau von JLCPCB nicht belegen. Die Bestückungsdatei enthält Korrekturen für 75 Teile, davon 67 nur vermutet. Das ist kein Befund: Die Prüfliste nimmt das Soll aus der Platine und nicht aus der Korrektur, ein falscher Korrekturwert fällt beim Vergleich mit der Vorschau auf. Jede der 160 Zeilen hat jetzt ein Soll. Die Prüfung aller 160 Zeilen ist Pflicht vor der Bestellung. Dieses Review deckt sie nicht ab.

Eigene Grundprüfungen in Runde 5:

| Prüfung | Ergebnis |
|---|---|
| Prüfsumme der Platine | `a647fafb…edf3`, gleich Runde 4. Die Prüfungen an der Platine aus Runde 4 gelten weiter und sind nicht wiederholt: DRC 0 / 0 / 0 mit Schaltplanabgleich, Vergleich mit Runde 3 Objekt für Objekt, Bestückungsdruck im Gerber gegen Editor und gegen Lötstoppöffnungen. Die Schaltplandateien sind unverändert (jüngste vom 2026-12-24 01:07) |
| Gerber und Bohrdaten: `fertigung_probe9/gerber` gegen `fertigung_probe6/gerber` | 16 Dateien. In 15 Dateien sind je 2 Zeilen verschieden, beide nennen das Erstellungsdatum. In der Job-Datei ist 1 Zeile verschieden, ebenfalls das Erstellungsdatum. **Sonst zeilengleich.** `fertigung_probe6/gerber` war in Runde 4 zeilengleich mit meinem eigenen Export dieser Platine |
| Archiv `mux-v2_gerber.zip` | 13 Dateien: genau die 11 Lagen und 2 Bohrdateien. Jede bytegleich mit der Datei im Ordner. Jede Gerber-Datei endet mit `M02*`, jede Bohrdatei mit `M30` |
| Stückliste und Bestückungsdatei gegen Runde 4 | `mux-v2_bom.csv` und `mux-v2_cpl.csv` sind bytegleich mit `fertigung_probe6/` |
| Prüfliste `mux-v2_drehpruefung.csv` | 160 Zeilen, 15 Spalten. Gegenüber Runde 4: zwei neue Spalten, „Pin 1 liegt“ in 9 Zeilen von leer auf „in der Mitte“, Stand in 7 Zeilen von „belegt“ auf „vermutet“. Sonst gleich. Alle Spalten mit eigenem Code aus Pads und F.Fab der Platine nachgerechnet: 0 Abweichungen, siehe Abschnitt 3.3 |
| Bestückungszeichnung | Ein eigener Lauf einer Kopie von `zeichnung.py` ergibt dasselbe Bild wie das PDF im Paket (400 dpi, 0 Pixel verschieden). Lage aller 379 Referenzen, 151 Punkte und aller Linien mit eigenem Code ausgewertet. Ganzes Blatt und 16 Ausschnitte mit pdftocairo angesehen. Ergebnis bei F-38 in Abschnitt 1.2 |
| Druckansichten oben und unten | A3, keine Schrift eingebettet. Legende und Balken vorhanden und lesbar. Der Code für die zwei Ansichten ist bis auf Legende und Balken derselbe wie in Runde 4 |
| Skripte | `fertigung.py`, `zeichnung.py`, `gerber.py` und `druck_check.py` gelesen, `via_paste.py` ist unverändert. Lauf einer Kopie von `druck_check.py` auf der Platine: kein Fund, kleinster Abstand 0,140 mm, Ende ohne Fehler. `gerber.py` bricht an zwei eigenen Testdateien mit `%SR…` und `%MOIN` ab. Die 4 Prüfplots und die 9 Lagen des Pakets ohne `%LPC` liest es ohne Abbruch |
| Prüfnachweise im Paket | `drc.json` 0 / 0 / 0 (vom 2026-12-24 05:52). `serial_mark.json` und `mounting_holes.json` bestanden, je mit der Prüfsumme der Platine |
| ERC | Nicht neu gerechnet. Der Schaltplan ist unverändert, der Schaltplanabgleich im DRC des Pakets ist ohne Meldung |

## 1. Fehlertabelle

### 1.1 Neue Befunde aus Runde 5

F-42 und F-43 sind Hinweise. Keiner betrifft Platine, Gerber, Bohrdaten, Stückliste oder Bestückungsdatei. Keiner verlangt eine Änderung.

| ID | Schwere | Ort | Befund | Beleg | Erwartete Änderung | Prüfung zum Schließen | Status |
|---|---|---|---|---|---|---|---|
| F-42 | Hinweis | `generator/zeichnung.py` Zeile 2, 46 bis 49, 63, 66 bis 68. `mux-v2_bestueckungszeichnung.pdf`: SW1001 (152,6 / 85,6), D903 (134,3 / 99,9) | Reste an der neuen Zeichnung, alle ohne Folge für die Lesbarkeit. (1) Bei SW1001 entfernt das Skript 3 von 23 Linien des eigenen Teils: 2 Vielecke und 1 Kreis, das ist der Umriss des Tasterkörpers. Stehen bleiben die 4 Anschlüsse und 4 Eckschrägen rund um die Referenz. Der Kommentar in Zeile 67 („der Umriss bleibt immer stehen“) trifft hier nicht zu. Als Umriss gilt nur eine Form über die ganze Hüllbox oder eine Strecke auf einer Seite der Hüllbox. Der Körper von SW1001 ist kleiner als die Hüllbox mit den Anschlüssen. Bei den anderen 369 bestückten Teilen bleibt der Umriss ganz. Entfernt sind insgesamt 173 Linien an 32 Teilen: das Diodensymbol in 24 Dioden, innere Linien in 7 LEDs und die 3 Linien von SW1001. (2) Bei D903 steht der Punkt für die Kathode 0,04 mm neben der letzten Ziffer. Im Bild berührt er die „3“. (3) 24 Referenzen stehen näher als 0,05 mm am eigenen Rahmen, die engste 0,026 mm (D504). Keine berührt ihn. (4) Der Maßstab ist 1,52 : 1. Die Kopfzeile des Skripts sagt „etwa 1,6:1“. Legende und Balken reichen 21,2 mm über die rechte Platinenkante und vergrößern das Bild. Die kleinste Schrift (0,45 mm, 67 Referenzen) ist gedruckt 0,68 mm hoch. Mit dem Balken von 50 mm ist die Zahl entbehrlich. (5) Zeile 63 meldet „Text am Rahmen“ nur für Schrift unter 0,8 mm. Heute ohne Wirkung: Die Meldung ist leer, die eigene Auswertung findet 0 Berührungen. | Lauf einer Kopie des Skripts mit Protokoll (Texte, Punkte, entfernte Linien). Flächen der Zwischenplatine aus pcbnew, Auswertung mit shapely. Ausschnitte mit pdftocairo (500 bis 1400 dpi) bei SW1001, D903 und um U501 mit D504. Maßstab im Bild gemessen (400 dpi): 23,915 Pixel je mm Platine. | Keine nötig. Bei Gelegenheit: geschlossene Formen des Körpers als Umriss werten, den Punkt gegen den Text prüfen, die Kopfzeile berichtigen. | – | Hinweis |
| F-43 | Hinweis | `fertigung/bestellhinweise.md` Zeile 79, 89 und 90 | (1) Schritt 2 vergleicht die Lage von Pin 1 mit der Vorschau. Er sagt nicht, woran Pin 1 in der Vorschau zu erkennen ist. JLCPCB schreibt in seiner Hilfe über den roten Punkt der Vorschau: „we do not call the red dot pin 1, but a marking only“. Der Punkt ist danach ein Lagezeichen, das zum Zeichen im Bestückungsdruck passen soll. Laut derselben Seite beurteilt JLCPCB die Polung nach dem Bestückungsdruck und bestückt bei einem Widerspruch zwischen Druck und Bestückungsdatei nach dem Druck. Der Druck dieser Platine trägt solche Zeichen. Raster über die 97 Teile, die auch verdreht passen: Bei 66 liegt der Schwerpunkt des eigenen Drucks auf der Seite von Pin 1 (Elkos SMD, Dioden, LEDs, SOIC, TSSOP, SOT-23-6, U1201, Y1201). Am Bild angesehen, je ein Teil der Bauform: C601 (Plus an Pad 1), U603 (Kerbe am Ende mit Pin 1), U602 und J103 (Winkel an Pad 1), J502 (Dreieck an Pad 1), J603 (Schräge und Minus an Pad 1). Kein Zeichen haben die 9 SMA-Buchsen, dort gibt die Platinenkante die Richtung vor, und SW1001 (um 180° gedreht ohne Folge). Nicht angesehen: J501, J1001, J1002 (die Buchsenleisten sind um 180° gedreht ohne Folge). (2) Zeile 79 nennt als Stand des Bestands „zuletzt 24.12.2026“. Der Nachweis `validation/2026-12-24-sourcing/` nennt als Bestand bei JLCPCB den Katalogabzug vom 26.10.2026. Stichprobe C496551: 136 245 Stück im Nachweis und im Abzug. Der Punkt steht richtig auf „offen“. (3) Schritt 3 nennt als Beispiele alle Dioden und die Stecker. Die 9 Dioden in SOT-23 (D101, D102, D201, D202, D301, D302, D401, D402, D506) und J601, J701, J801, J1201 passen verdreht nicht auf die Pads und gehören nicht zu den 97. Maßgeblich ist die Spalte, sie stimmt. | Hilfeseite von JLCPCB „PCB Assembly FAQs, Part 2“, Abruf am 2026-12-24 über das Abrufwerkzeug. Es liefert eine Zusammenfassung mit Zitaten, nicht den Seitentext. Die Vorschau selbst habe ich nicht gesehen. Druck: eigene Geometrie aus pcbnew und Bild aus dem eigenen Gerber. Bestand: `bestand.csv` und örtlicher Katalogabzug (Stand 2026-10-26). | Keine nötig. Möglich: in Schritt 2 ergänzen, dass der rote Punkt ein Lagezeichen von JLCPCB ist und im Zweifel das Zeichen im Bestückungsdruck gilt. In Zeile 79 den Abzug vom 26.10.2026 nennen. | – | Hinweis |

### 1.2 Befunde aus Runde 4 mit Nachprüfung

Je Befund selbst nachgeprüft, nicht anhand der Nachweise des Hauptagenten. Der Wortlaut der Befunde ist gekürzt.

| ID | Schwere | Ort | Befund (Runde 4) | Nachprüfung Runde 5 | Status |
|---|---|---|---|---|---|
| F-41 | klein | `mux-v2_drehpruefung.csv`, Zeilen J101, J102, J201, J202, J301, J302, J401, J402, J503. `generator/fertigung.py` Zeile 50 bis 61. `fertigung/bestellhinweise.md` Zeile 89. Auf der Platine: 9 SMA-Buchsen an der oberen Kante, x = 16,5 bis 173,2, y = 4,2 | In der Prüfliste fehlte das Soll für die 9 SMA-Buchsen. Ihr Padbild passt in 4 Drehlagen, richtig ist nur eine | Die Prüfliste hat zwei neue Spalten. „Pin 1 liegt“ ist in keiner Zeile mehr leer: 151 Zeilen nennen eine Richtung, die 9 SMA-Buchsen „in der Mitte“. „Merkmal Koerper“ nennt bei diesen 9 Zeilen „Koerper ragt nach oben (4.2 mm)“. Eigene Rechnung: Die Mitte des F.Fab-Umrisses liegt 4,25 mm über der Mitte der Pads, die Richtung stimmt. Schritt 2 der Bestellhinweise nennt die Buchsen: Sie müssen nach oben über die Platinenkante zeigen. Zeile 60 von `fertigung.py` bricht ab, wenn ein Teil weder Richtung noch Körpermerkmal hat. Beide Spalten für alle 160 Zeilen nachgerechnet, 0 Abweichungen (Abschnitt 3.3). Für jedes der 97 Teile, die auch verdreht passen, ändert jede passende falsche Drehung das Wort in „Pin 1 liegt“ (87 Teile bei 180°, U1201 bei 90°, 180° und 270°) oder die Richtung des Körpers (9 SMA-Buchsen). Gerber, Bohrdaten, Stückliste und Bestückungsdatei sind gleich geblieben. Grenze: Ob die Vorschau von JLCPCB Pin 1 und den Körper zeigt, kann ich nicht prüfen (F-43, Abschnitt 7) | behoben |
| F-37 | Hinweis | `generator/zeichnung.py` Zeile 2 und 79 bis 83. Die drei PDF | Maßstab 1,6 : 1 statt 2 : 1. Weder Maßstab noch Revision noch Erklärung des Punkts auf dem Blatt | Alle drei Blätter tragen unter der Platine eine Zeile mit Titel, „Rev. A“ und Blattname, dazu einen Balken „50 mm“. Der Balken ist auf allen drei Blättern 50,0 mm in Platinenmaß lang (gemessen an der Zwischenplatine, beim Druck unten gespiegelt). Die Zeichnung erklärt Punkt und Stern: Punkt = Pin 1, bei Diode und LED die Kathode, beim Elko Plus, Stern = nicht bestückt. Die Kopfzeile des Skripts nennt nicht mehr 2 : 1. Der Maßstab ist jetzt 1,52 : 1 (F-42). Alle drei PDF sind A3 und enthalten keine Schrift | umgesetzt |
| F-38 | Hinweis | `generator/zeichnung.py` Zeile 42 bis 72. `mux-v2_bestueckungszeichnung.pdf` | Referenz nur gegen andere Referenzen geprüft. 154 Referenzen berührten den eigenen Rahmen. Bei den SMA-Buchsen lief die Platinenkante durch die Referenz. Nicht bestückte Teile waren nicht gekennzeichnet | Der Code für die Lage des Texts ist neu. Stufe 1 sucht eine Stelle im eigenen Umriss ohne eigene Linie (Zeile 50 bis 56), Stufe 2 verkleinert die Schrift (Zeile 58 bis 62). Eigene Auswertung aller 379 Referenzen an der Zwischenplatine: Die 370 bestückten Teile haben genau eine Referenz ohne Stern, die 9 nicht bestückten (H1 bis H4, JP601, JP602, JP701, JP702, JP801) eine mit Stern. Keine fehlt, keine ist doppelt. Referenz auf einer eigenen Linie: 0 (Runde 4: 154). Referenz näher als 0,1 mm an einer fremden Linie: 0. Zwei Referenzen näher als 0,1 mm: 0. Referenz näher als 0,15 mm an der Platinenkante: 0. Mitte einer Referenz in einem fremden Umriss: 0. Linie zwischen den Zeichen einer Referenz: 0. Die Referenzen der SMA-Buchsen stehen jetzt auf der Platine (J101 bei 60,3 bis 64,0 / 3,0 bis 4,4). Außerhalb des eigenen Umrisses steht nur der Text der 5 nicht bestückten Lötbrücken, sie haben keinen Umriss auf F.Fab. Jedes der 370 bestückten Teile hat eigene Linien. Schrifthöhen: 122 × 1,2 mm, 5 × 1,0, 52 × 0,8, 13 × 0,7, 11 × 0,6, 109 × 0,5, 67 × 0,45. 151 Punkte: alle Teile der Prüfliste außer den 9 SMA-Buchsen. Jeder liegt näher an Pad 1 als an jedem anderen Pad des Teils, keiner widerspricht der Prüfliste, keiner steht an einem nicht bestückten Teil. Angesehen mit pdftocairo: das ganze Blatt und 16 Ausschnitte (Legende, R102, R202 und R402 mit Nachbarn, SMA-Reihe mit J503, J102, J101, JP601 und JP602, JP801 mit D802 und D803, U501 mit D501 bis D506, LAN mit FB1201, U1201, Y1201, SW1001 einzeln, Pico mit U502, U503, U1002, U1003, U1006, U1004 mit U1005, unterer Rand mit D601, D701, J601 bis J603 und H3, einzeln D601, D1001, D903). Dort fehlt kein Umriss außer dem Körper von SW1001, keine Referenz ist unlesbar, keine steht am falschen Teil. Reste in F-42. Unverändert und heute ohne Wirkung: Fehlt Pad „1“, nimmt Zeile 69 Pad „A“ vor „K“ | umgesetzt, Reste in F-42 |
| F-39 | Hinweis | `fertigung/drehkorrekturen.csv`, `fertigung/drehkorrekturen_beleg.md`, `fertigung/bestellhinweise.md` Zeile 86 und 90, `mux-v2_drehpruefung.csv` | „belegt (15 Teile)“ zu weit gefasst, Beleg nicht im Projekt. Schritt 3 der Bestellhinweise unvollständig. Soll bei 4 Teilen grob | (1) Die Tabelle hat die Spalte `belegt_fuer`, dort stehen nur C408389 und C20917. Die Prüfliste führt danach 8 Teile als „belegt“ (D101, D201, D301, D401, Q602, Q702, Q1001, Q1002), 67 als „vermutet“ und 85 als „keine Angabe“. Eigene Rechnung gleich. Die Bestellhinweise nennen dieselben Zahlen. Der Beleg liegt jetzt im Projekt. Seine Angaben zum KiCad-Footprint stimmen (Pad 1 links oben, Pad 2 links unten, Pad 3 rechts). Mit den dort genannten Lagen bei EasyEDA folgt der Unterschied von 180°. Die Angaben zu EasyEDA selbst konnte ich nicht nachprüfen. (2) Schritt 3 verweist jetzt auf die Spalte „passt auch gedreht um“ mit 97 Teilen. Die Spalte ist nachgerechnet. Sie enthält alle in Runde 4 vermissten Teile, die Relais stehen nicht mehr dort. (3) Das Soll von U601, U701 („unten“) und U603, U703 („rechts“) ist weiter grob, aber nicht falsch. (4) J601, J701, J801 unverändert, jetzt mit dem Merkmal „Koerper ragt nach unten (8.6 mm)“. Die Winkel in der Bestückungsdatei sind unverändert | umgesetzt |
| F-40 | Hinweis | `generator/fertigung.py` Zeile 29 bis 32 und 39. `generator/gerber.py` Zeile 21. `generator/druck_check.py` | Stellen, an denen ein künftiger Fehler still durchgehen könnte (Nummern wie in Runde 4) | Umgesetzt: (1) `fertigung.py` bricht ab, wenn das Archiv nicht genau die 13 Dateien enthält oder eine Datei nicht mit `M02*` oder `M30` endet. (2) Es bricht ab, wenn ein Teil ohne LCSC-Nummer nicht FID, H, JP oder TP heißt und nicht als „nicht bestücken“ markiert ist. (6) `gerber.py` bricht bei jedem unbekannten Befehl mit „%“ ab. Am Lauf geprüft: Abbruch bei `%SR…` und bei `%MOIN`, kein Abbruch an den Dateien dieser Platine. (8) `druck_check.py` wertet einen Abstand unter 0,10 mm als Fehler. Lauf auf der Platine: kleinster Abstand 0,140 mm, kein Fehler. (1) und (2) habe ich gelesen, nicht ausgelöst. Nicht geändert und weiter ohne heutige Wirkung: (3) Ein Muster ohne Treffer bleibt still, heute treffen alle 8. (4) Auswahl der Prüfliste. (5) Keine Behandlung der Unterseite, heute liegt kein Teil unten. (6) Bohrungen in Blenden werden nicht gelesen. (7) Der Nullpunkt ist fest | umgesetzt, Reste ohne heutige Wirkung |

### 1.3 Befunde aus Runde 3 mit Nachprüfung

Je Befund selbst nachgeprüft, nicht anhand der Nachweise des Hauptagenten. Der Wortlaut der Befunde ist gekürzt. Die Spalte nennt den Stand aus Runde 4, Zusätze aus Runde 5 sind bezeichnet.

| ID | Schwere | Ort | Befund (Runde 3) | Nachprüfung Runde 4 | Status |
|---|---|---|---|---|---|
| F-30 | klein | Unterseite: Netzname „+3V3A“, TP504 (159,7 / 66,7), TP101 (159,5 / 72,1) | Der Netzname stand 0,48 mm unter TP504 und 0,62 mm über der Referenz „TP101“ und las sich als Beschriftung von TP101 | „+3V3A“ steht jetzt bei (157,36 bis 162,04 / 62,95 bis 64,10). 0,27 mm darunter folgt die eigene Referenz „TP504“, dann das Pad, 1,88 mm unter dem Namen. Dasselbe Bild wie bei „+3V3_LAN“ an TP1201. Nächste fremde Referenz: TP1009 4,69 mm, TP101 5,63 mm. Für alle 17 Netznamen ist die nächste fremde Referenz mindestens 1,53 mm entfernt (LAN_1V2 zu TP1201). Die neue Regel 1,2 mm ist erfüllt. Für jeden der 17 Namen trägt der nächste Testpunkt das genannte Netz. Am Gerber-Bild angesehen. Rest ohne Folge: 1,11 mm über dem Namen liegt der Lötstift 16 von J1001 (ADC_MISO). Name und Referenz „TP504“ bilden aber einen Block | behoben |
| F-31 | klein | `generator/druck_check.py` | Die Prüfung las ein PDF-Bild statt der Gerber-Daten | Das Skript plottet F.SilkS, B.SilkS, F.Mask und B.Mask als Gerber ohne Abzug der Öffnungen und liest sie mit `generator/gerber.py`. Eigener Lauf einer Kopie: Platine aus Runde 2 endet mit Fehler, Funde bei (183,13 / 15,60) mit 0,0150 mm² und bei (184,67 / 15,60) mit 0,0080 mm². Das sind die zwei Pads von C1104. Dazu meldet es 4 Texte mit eigenem Zeilenabstand. Neue Platine: kein Fund, kleinster Abstand 0,140 mm. `fertigung.py` Zeile 22 bricht bei einem Fund ab. Der Leser `gerber.py` ist gegen die Flächen aus pcbnew geprüft, siehe Q4 | behoben |
| F-32 | klein | `mux-v2_bestueckungszeichnung.pdf`, zwei Druckansichten | Referenzen von 229 Teilen verdeckt, 57 Teile ohne lesbare Referenz, darunter R102, R202, R402 | Neue Zeichnung aus `generator/zeichnung.py`: F.Fab und Umriss, ohne Pads und Werte, schwarz auf weiß, A3. Texte sind Flächen, das PDF enthält keine Schrift. Ein eigener Lauf einer Kopie des Skripts ergibt dasselbe Bild (400 dpi, 0 Pixel verschieden). Alle 370 bestückten Teile haben genau eine Referenz. Jede liegt ganz im eigenen Umriss. Keine ragt in einen fremden Umriss, keine zwei stehen näher als 0,1 mm, keine Linie eines fremden Teils berührt eine Referenz. R102 (48,2 bis 49,8 / 45,8 bis 46,3), R202 (86,8 bis 87,4 / 36,7 bis 38,3) und R402 (175,2 bis 175,8 / 47,4 bis 49,0) stehen im eigenen Rechteck und sind lesbar. U602, U702, U901 und JP801 haben jetzt eine Referenz. 169 Punkte an Pad 1 (160 an den Teilen der Prüfliste, 9 an nicht bestückten Teilen): Jeder liegt näher an Pad 1 als an jedem anderen Pad des Teils. Keiner widerspricht dem Soll der Prüfliste. Die Druckansichten zeigen den ganzen Druck (geschwärzte Fläche oben 1360 mm² bei 1303 mm² Druck und rund 68 mm² Umriss, unten 198 mm² bei 137 mm² und 68 mm²). Reste als Hinweis: F-37 und F-38. Runde 5: Beide sind umgesetzt. Die neue Zeichnung hat 151 Punkte: keine mehr an den 9 nicht bestückten Teilen und an den 9 SMA-Buchsen, deren Pin 1 in der Mitte liegt. Keine Referenz berührt den eigenen Rahmen | behoben |
| F-33 | klein | `mux-v2_cpl.csv`, `generator/fertigung.py`, Bestellhinweise Punkt 1 | Keine Stelle für Korrekturen, Lage bei 30 Teilen nicht die Mitte, keine Teileliste mit Soll | (1) Lage: Mitte der Hüllbox aller nummerierten Pads. Aus den Pad-Flächen mit eigenem Code nachgerechnet: 370 Teile, 0 Abweichungen (Toleranz 0,006 mm). Geändert genau bei den 30 Teilen aus Abschnitt 3.4. (2) Drehung: Winkel aus KiCad plus Korrektur aus `fertigung/drehkorrekturen.csv`. 8 Muster, jedes trifft mindestens ein Teil, kein Teil trifft zwei. 75 Teile mit Korrektur (31 × 180°, 44 × 270°), 295 ohne. 0 Abweichungen. (3) Prüfliste `mux-v2_drehpruefung.csv`: 160 Zeilen, alle Spalten nachgerechnet, 0 Abweichungen, siehe Abschnitt 3.3. In 9 Zeilen ist das Soll leer, obwohl die Richtung zählt (F-41). (4) Der Ablauf steht in den Bestellhinweisen. Die Drehlage selbst bleibt unbelegt: 60 Teile „vermutet“, 15 „belegt“ (siehe F-39), 85 ohne Angabe. Das ist die Pflichtprüfung vor der Bestellung, kein offener Befund. Runde 5: Das Soll der 9 SMA-Buchsen ist ergänzt (F-41 behoben). Der Stand lautet jetzt 8 belegt, 67 vermutet, 85 ohne Angabe | behoben |
| F-34 | Hinweis | `fertigung/bestellhinweise.md` | Lücken für eine Bestellung ohne Rückfragen | Ergänzt und nachgeprüft: Dateiliste (stimmt mit Archiv und Paket), Farben, Via-Abdeckung (alle 3228 Vias ohne Öffnung, Lötstopp unverändert), ENIG als Vorschlag mit Entscheidung bei Luis, UL nicht nötig, Menge mit Bestätigung durch Luis, Bestätigung der Bauteillage, Prüfliste und Ablauf zu Punkt 1, LAN_TX_P auf L4. Zahlen stimmen: 160 Zeilen, 15 / 60 / 85, 96 Teilenummern, 370 Teile, 38 bedrahtet, 52 Extended, Versatz 1,9 bis 24,1 mm. Reste in F-39. Runde 5: F-39 ist umgesetzt, die Bestellhinweise nennen jetzt 8 / 67 / 85 | umgesetzt |
| F-35 | Hinweis | `mux-v2_gerber.zip`, Schriftfeld | Bohrpläne und Job-Datei im Archiv, Revision „rev?“ | Das Archiv enthält 13 Dateien, keine Bohrpläne, keine Job-Datei. Schriftfeld: Titel, Datum 2026-12, Rev. A. Die Gerber nennen als Revision „A“ | umgesetzt |
| F-36 | Hinweis | Bestückungsdruck oben | „3V3“ und „C203“ 0,16 mm, „R1208“ und „C1205“ 0,26 mm hintereinander | „C203“ steht bei (110,38 bis 113,32 / 15,41 bis 16,36): 0,66 mm neben „4 GND“ und 0,71 mm von „3V3“. „R1208“ bei (164,89 bis 168,55 / 101,21 bis 102,16): 0,46 mm neben „C1205“. Mit versetzt: C202 (0,33 mm schräg unter „D202“, andere Zeile), R107 (0,59 mm neben „C102“), R801 (0,22 mm neben „R708“, aber 0,75 mm höher, also keine gemeinsame Zeile). Neue Regel „in einer Zeile 0,6 mm zu Funktionstexten, 0,4 mm zu Referenzen“: oben 0 Verstöße bei 393 Texten. Regel aus F-27: 0 Verstöße. Kein Text auf einem Pad. Unten stehen „TP503“ und „TP505“ 0,27 mm nebeneinander, je über dem eigenen Pad und in der Höhe versetzt, unverändert seit Runde 2. „J603“ und „C510“ unverändert | umgesetzt |

### 1.4 Befunde aus Runde 2 mit Nachprüfung

Geprüft am eigenen Gerber-Export von F.Silkscreen und B.Silkscreen, nicht im Editor und nicht an den Nachweisen des Hauptagenten. Die Spalte nennt den Stand aus Runde 3, Zusätze aus Runde 4 sind bezeichnet.

| ID | Schwere | Ort | Befund (Runde 2) | Nachprüfung Runde 3 | Status |
|---|---|---|---|---|---|
| F-25 | klein | Legenden HEAD 1 bis HEAD 4 | Plot beachtet `line_spacing` nicht, HEAD 4 auf der Kontur von J403 und auf den Pads von C1104 | Jede Zeile ist ein eigener Text. Kein `line_spacing` in der Datei. Gerber gleich Editor. HEAD 1 bis 3: Titel bei y = 8,77 bis 9,92, darunter 5 Zeilen im Raster 1,40 mm bis y = 16,94. Nächster fremder Druck 0,22 mm (Referenz C303), nächstes Pad 0,36 mm (R208 Pad 1). HEAD 4: Liste bei (180,58 bis 184,58 / 8,29 bis 14,62) im Raster 1,29 mm, Titel bei (185,46 bis 190,13 / 8,15 bis 9,34). Nächste Pads R408 0,43 mm und C1104 Pad 2 0,50 mm. Frei von der Kontur von J403. Die Zeile „3 RSV 3,3V“ ist jetzt „3 RSV“ und „3V3“. Die Legende stimmt weiter mit den Pins (1 = 5 V, 4 = GND). | behoben |
| F-26 | klein | Unterseite, TP1201, TP1202 | Netznamen stehen neben dem falschen Testpunkt | „LAN_1V2“ (160,5 bis 166,5 / 87,7 bis 88,9): 0,46 mm zu TP1202, 1,99 mm zu TP1201. „+3V3_LAN“ (165,6 bis 172,8 / 91,7 bis 92,9): 1,83 mm zu TP1201, direkt unter dessen Referenz, 4,40 mm zu TP1202. Alle 17 Netznamen stehen am nächsten bei einem Punkt mit diesem Netz, der kleinste Vorsprung vor einem anderen Punkt ist 1,2 mm (+5VA). Alle 43 Referenzen unten stehen am nächsten beim eigenen Punkt, kleinster Vorsprung 0,58 mm (TP506). Bild bestätigt. Runde 4: „+3V3A“ ist versetzt (F-30 behoben), die Aussagen dieser Zeile gelten weiter. | behoben |
| F-27 | klein | Referenzen R102, R202, R302, J402 und 14 weitere | Referenz steht am fremden Teil | Oben 311 Referenzen sichtbar, 71 ausgeblendet. Regel „höchstens 0,35 mm neben dem eigenen Teil oder näher am eigenen als an jedem fremden“: 0 Verstöße. R102, R202, R402 ausgeblendet. „R302“ senkrecht bei (149,2 bis 150,1 / 43,9 bis 46,8), 0,15 mm vom eigenen Teil. „J402“ senkrecht bei (157,2 bis 158,2 / 8,5 bis 11,3), 0,09 mm von der eigenen Buchse, nicht mehr hinter „HEAD 3“. Ausgeblendet sind auch C502, C509, C603, C703, C705, D101, R602, R702, R1001, R1005, R1017, R1022, R1205, R1209. `bringup_procedure.md` Schritt 9 verweist auf die Bestückungszeichnung. Runde 4: Die neue Zeichnung zeigt alle diese Teile lesbar (F-32 behoben). | behoben. Auflage Zeichnung erfüllt (Runde 4) |
| F-28 | Hinweis | Durchgangstest, Abweichung A8 | Testpunktmatrix nennt 125 mV statt 127 mV | `test_strategy/testpoint_matrix.csv`: TP101 bis TP401 „121 bis 133 mV bei 0,254 V (Rechnung 127 mV)“. Die Annahme von A8 liegt bei Luis. | umgesetzt, Annahme A8 beim Nutzer |
| F-29 | Hinweis | Ordner `datasheets/` | 9 Datenblätter der bestellten Teile fehlen | Laut Prüfauftrag offen, bis Luis dem Herunterladen zustimmt. Vor Gate 6 ergänzen. | Hinweis, offen bis Gate 6 |

### 1.5 Befunde aus Runde 1 mit Nachprüfung

Die Spalte „Nachprüfung Runde 2“ nennt die eigene Messung in Runde 2. Der Wortlaut der Befunde aus Runde 1 ist gekürzt. In Runde 3 bis 5 sind Kupfer, Bohrungen, Footprints und Netze unverändert, die Messwerte gelten weiter. Zusätze aus Runde 3 und 4 sind als solche bezeichnet.

| ID | Schwere | Ort | Befund (Runde 1) | Nachprüfung Runde 2 | Status |
|---|---|---|---|---|---|
| F-03 | blockierend | Seriennummernfeld (186 bis 194 / 112 bis 120) | 8 Vias im Feld und im Streifen darunter | Feld 8,0 × 8,0 mm gefüllt. Im Feld, im 2-mm-Streifen darunter und im Rand von 0,5 mm liegen kein Via, kein Pad, kein anderer Druck und kein Bauteilhof. `serial_mark.json` bestanden, DRC 0. | behoben |
| F-01 | wichtig | U602 (4,4 / 63,5), U702 (51,4 / 63,5) | Bohrung 0,7 mm für B0512S | Eigener Footprint `mux:Converter_EVISUN_BxxxxS-1WR3_THT`: Bohrung 1,0 mm, Pad 1,7 × 2,0 mm, Padlage unverändert. | behoben |
| F-04 | wichtig | J1201, Körper (179,2 bis 200,5 / 85,6 bis 101,5), SHIELD_LAN | GND-Kupfer unter der Buchse auf allen Lagen, Schirm 0,15 bis 0,25 mm neben GND | F.Cu und B.Cu unter dem Körper: nur Pads, die Stichleitungen der LAN-Paare, die Schirmverbindung und +3V3 der LEDs. Kein GND, kein Via. Sperrfläche „LAN-Buchse frei“ (179,4 bis 199,7 / 84,0 bis 103,0). SHIELD_LAN zu GND: 1,5 mm auf allen 4 Lagen, zu GND24 3,4 mm. C1215 hängt über 3,5 mm Leiterbahn (0,8 mm breit) an der Schirmlasche. DRC-Regel „Schirm LAN“ 1,5 mm ohne Meldung. Rest: LAN_RX_P läuft auf F.Cu 0,41 mm an Pin 8 vorbei, Pads der Buchse selbst 1,04 mm (Pin 6) und 1,34 mm (Pin 7). | behoben, Rest hingenommen mit Grund (Bauform der Buchse, siehe R2-Q1) |
| F-05 | wichtig | Durchgangstest, R102 bis R402, R103 bis R403 | Fehlerstrom mit Messzweig 20,7 bis 21,0 mA, D5 verlangt unter 20 mA | R102 bis R402 = 120 Ω, R103 bis R403 = 22 kΩ in Netzliste und Platine. Eigene Rechnung: Begrenzer (2,1 V − 0,27 V) / 120 Ω = 15,3 mA, Messzweig 1,3 mA bei −30 V und 1,2 mA bei +30 V, Summe 16,6 und 16,5 mA. Warm (Vth −2,38 V) 18,8 mA. Mit 1 % Toleranz 19,0 mA. Stimmt mit `dig.txt` überein. Abweichung A8 im README, T09 misst am warmen Muster. | behoben (Rechnung), Messung in T09 |
| F-02 | klein | U901 (151,5 / 115,0) | Bohrung 1,2 mm | 1,3 mm, Pad 2,2 mm. | behoben |
| F-06 | klein | D607, D608, D707, D708 | LEDs ohne Funktionstext | „EIN A“ (24,2 / 93,2), „10R EIN“ (41,4 / 62,0), „EIN B“ (71,2 / 93,2), „10R EIN“ (88,4 / 62,0). Zuordnung stimmt mit der Netzliste. | behoben |
| F-07 | klein | Trennstelle 24 V, C905 (160,1 / 129,7) | 2,40 mm statt 3 mm, 1,20 mm auf F.Cu | Netzklasse V24 zu allen anderen Netzen: 3,0 mm auf In1, In2 und B.Cu. Auf F.Cu 1,8 mm, nur zwischen den Pads von C905. DRC-Regeln „Trennstelle 24 V“ 3 mm und Ausnahme 1,75 mm nur für Teile von C905. | behoben |
| F-08 | klein | PGND zu GND, Zuleitung H3, Pad H3 | 0,40 mm auf In2, keine DRC-Regel | Zuleitung jetzt bei x = 1,2 auf In2. PGND zu GND 3,0 mm auf allen Lagen außer den benannten Ausnahmen: Pad H3 1,74 bis 1,79 mm (Regel 1,75 mm), JP801 und R802 0,3 mm in der Fläche „PGND-Verbindung“. README R4 nennt die Ausnahmen. | behoben |
| F-09 | klein | J801, J802 | Textblock nicht eindeutig | „DUT OUT 30 V 8 A“ (103,6 / 124,3) über J801, „LAST 30 V 8 A“ (117,0 / 130,8) über J802. Polzeichen aller 8 Leistungsbuchsen stimmen mit den Netzen. | behoben |
| F-10 | klein | Druck oben: K301, HEAD 1 bis 4, Q102, Q302, F901, F801 | Texte überdeckt oder auf Pads, Druckabstand 0 | K301 und HEAD 3 getrennt (4,3 mm). Kein Referenztext näher als 0,148 mm an einem Pad. Titel HEAD 1 bis 3 frei. `min_silk_clearance` 0,1 mm statt 0,15 mm: bei 0,15 mm meldet KiCad 9 Stellen zwischen 0,10 und 0,15 mm ohne Überlappung, das ist annehmbar. Runde 3: HEAD 4 ist frei, F-25 behoben. | behoben |
| F-11 | klein | JP601, JP602, JP701, JP702 | Funktion nicht auf der Platine | Legenden „SCHALTER A: offen = langsam / JP601 (oben) schnell / JP602 (unten) sehr schnell“ bei (18,4 / 55,5), B bei (59,6 / 55,5). Lage oben und unten stimmt, Stufen stimmen mit 18 kΩ, 4,3 kΩ und 1,5 kΩ in `sw.txt`. | behoben |
| F-12 | klein | 10-Ω-Shunt, R605 bis R610, R705 bis R710 | Stränge ungleich angebunden, −0,05 % | R606 Pad 2 liegt auf einer Fläche (41,7 bis 47,6 / 74,7 bis 83,8) mit 4 Vias zur Fläche auf B.Cu. R607 Pad 1 über 9,2 mm × 1,3 mm. Abgriffe R609 und R610 unverändert direkt an R605 Pad 1 und R606 Pad 2. Rest etwa 2 mΩ und 3,5 mΩ je Strang, Fehler +0,004 %. Pfad B gleich. | behoben |
| F-13 | klein | GEN_IN, GEN_BUS | 0,5 mm breit, etwa 42 Ω, nicht im README | Abweichung A9 im README mit Begründung. Breite unverändert. | hingenommen mit Grund (A9: elektrisch kurz, 1,1 ns) |
| F-14 | klein | BYP_EN_A, BYP_EN_B an GP26, GP27 | kein Reihenwiderstand | R1021 (148,6 / 81,7) und R1022 (173,9 / 76,2), je 10 kΩ zwischen J1002 Pin 11/12 und BYP_EN. Speicher, Gates und TP1007/TP1008 bleiben auf der Seite des 74HC74 (an +3V3). | behoben |
| F-24 | klein | Textgrößen oben | 325 Referenzen 0,8 mm mit 0,13 mm Strich, 9 Funktionstexte 0,8 mm | Alle 80 Funktionstexte oben und unten mindestens 1,0 mm hoch und 0,15 mm Strich. 327 Referenzen oben 0,8 mm hoch mit 0,15 mm Strich, 43 Referenzen unten 1,0 mm. Runde 3: oben noch 311 sichtbar. | Funktionstexte behoben. Referenzhöhe 0,8 mm hingenommen mit Grund, siehe R2-Q2. Auflage Zeichnung erfüllt (Runde 4, F-32 behoben) |
| F-15 | Hinweis | Unterseite, Testpunkte | nur Nummern | 17 Netznamen an den Versorgungs- und Massepunkten ergänzt. Runde 3: F-26 behoben. Runde 4: „+3V3A“ steht über der eigenen Referenz TP504, F-30 behoben. | umgesetzt |
| F-16 | Hinweis | Lagenaufbau | Kern εr 4,43 statt 4,6 | Platinendatei: Kern 1,065 mm mit εr 4,6, Prepreg 0,2104 mm mit εr 4,4. `manufacturing.json` bleibt bis Gate 6 auf `routing`. | behoben |
| F-17 | Hinweis | WJ500V auf Footprint Phoenix MKDS | Körperkontur 0,9 mm versetzt | Unverändert. | hingenommen (keine Wirkung auf Pins und Bohrung) |
| F-18 | Hinweis | Überstromschwelle 0,44 bis 0,54 A | – | Unverändert. Messung in T12. | hingenommen, Messung am Muster |
| F-19 | Hinweis | 10-Ω-Shunt, Mindestlast G5LE | – | Unverändert. Messung in T11 (10 µA). | hingenommen, Messung am Muster |
| F-20 | Hinweis | Kühlflächen BSP149 | – | Zonen unverändert. Verlust jetzt 0,46 W statt 0,54 W je Transistor. Messung in T09. | hingenommen, Messung am Muster |
| F-21 | Hinweis | Firmware-Pflichten | – | architecture.md, Abschnitt „Pflichten der Firmware“, Punkte 2 und 5 bis 8. | behoben |
| F-22 | Hinweis | Bestellung | Optionen nicht festgehalten | `fertigung/bestellhinweise.md` (Entwurf): Seriennummer, Impedanzkontrolle, ENIG, Prozessränder, 38 bedrahtete Teile. Runde 4: ergänzt, siehe F-34. | behoben |
| F-23 | Hinweis | `sw.py` ohne Ergebnis | – | `validation/2026-12-24-spice/sw.txt` liegt vor: höchstens 44 % der 100-µs-Grenze, 50 K bei Kurzschluss an 30 V. Gelesen, nicht neu gerechnet. | behoben |

## 2. Antworten

### 2.1 Fragen Q1 bis Q4 aus REVIEW-FINAL-05

| Nr. | Antwort |
|---|---|
| Q1 | **Ja, F-41 ist geschlossen. Beide Spalten stimmen für alle 160 Teile.** Jede Zeile hat ein Merkmal: 151 Zeilen eine Richtung von Pin 1, die 9 SMA-Buchsen „in der Mitte“ mit „Koerper ragt nach oben (4.2 mm)“. Schritt 2 der Bestellhinweise nennt die Buchsen. „Merkmal Koerper“: mit eigenem Code aus dem F.Fab-Umriss nachgerechnet, 160 von 160 gleich (20 gefüllt, 140 leer). „passt auch gedreht um“: mit eigenem Code aus Pad-Flächen und Bohrungen nachgerechnet, 160 von 160 gleich (87 × „180“, 10 × „90/180/270“, 63 leer). Eine Lesart ist dabei zu nennen: Bei 17 bedrahteten Teilen ist Pad 1 eckig und die anderen Pads rund. Lage und Bohrung sind deckungsgleich, die Padform nicht. Das Skript zählt sie als passend. Das ist richtig, denn das Teil lässt sich verdreht einsetzen. Reicht das Merkmal? Für die Liste ja: Bei jedem der 97 Teile ändert jede passende falsche Drehung das Wort in „Pin 1 liegt“ oder die Richtung des Körpers, 0 Ausnahmen. Für die Vorschau mit einer Grenze: Ich kann nicht prüfen, ob die Vorschau von JLCPCB Pin 1 oder den Körper zeigt. Laut JLCPCB ist der rote Punkt dort ein Lagezeichen und nicht sicher Pin 1 (F-43). Der Bestückungsdruck dieser Platine trägt bei den gepolten Teilen ein Zeichen auf der Seite von Pin 1 (Raster über 66 Teile und 6 Bilder, F-43). Daran lässt sich die Vorschau messen. |
| Q2 | **Ja.** Gerber und Bohrdaten: 16 Dateien, verschieden sind nur die Zeilen mit dem Erstellungsdatum (je 2 in 15 Dateien, 1 in der Job-Datei). Stückliste und Bestückungsdatei sind bytegleich mit `fertigung_probe6/`. Das Archiv enthält dieselben 13 Dateien, jede bytegleich mit dem Ordner. Die Platine hat dieselbe Prüfsumme wie in Runde 4. |
| Q3 | **Nein, kein neuer Fehler. Zwei Hinweise.** Zeichnung: Jedes der 370 bestückten Teile hat genau eine Referenz im eigenen Umriss. Keine Referenz berührt eine Linie, eine andere Referenz oder die Platinenkante. Keine steht am falschen Teil, keine ist in den angesehenen Ausschnitten unlesbar. Jeder der 151 Punkte liegt näher an Pad 1 als an jedem anderen Pad des Teils. Es fehlt kein Umriss, bis auf den Körper des Tasters SW1001: Dort bleiben nur Anschlüsse und Eckschrägen stehen, die Referenz ist lesbar und die Lage klar (F-42). Die 9 nicht bestückten Teile tragen einen Stern. Skripte: Die neuen Abbrüche lösen an dieser Platine nicht aus. `druck_check.py` endet ohne Fehler (0,140 mm bei einer Grenze von 0,10 mm). `gerber.py` liest die 4 Prüfplots und 9 Lagen dieser Platine und bricht an den zwei Testdateien ab. Die zwei Druckdateien des Pakets mit `%LPC` lehnt es wie beabsichtigt ab. Die Prüfliste aus dem neuen `fertigung.py` stimmt Zeile für Zeile mit der eigenen Rechnung. Einen vollen Lauf von `fertigung.py` habe ich nicht selbst gemacht. Hinweise: F-42 (Zeichnung) und F-43 (Bestellhinweise). |
| Q4 | **Ja, bestanden.** Kein Befund „blockierend“ oder „wichtig“ ist offen. Jeder Befund „klein“ ist behoben oder mit Grund hingenommen (F-13, Referenzhöhe aus F-24). Offen bleibt, was das Review nicht leisten kann: die Drehlage und Lage der Teile in der Vorschau von JLCPCB. Das ist die Pflichtprüfung für Luis vor der Bestellung. Was sonst für Luis bleibt, steht in Abschnitt 2.3. |

### 2.2 Weiter gültige Begründungen aus Runde 2

Diese zwei Antworten aus Runde 2 begründen Befunde mit dem Status „hingenommen“. Kupfer und Footprints sind unverändert, die Messwerte gelten weiter.

| Nr. | Antwort |
|---|---|
| R2-Q1 | **LAN_RX_P neben Schirmstift 8: annehmbar. Die Freistellung um Pin 8 auf In1 nicht verkleinern.** LAN_RX_P läuft auf F.Cu bei y = 90,39 mittig zwischen Pin 8 (Schirm, 180,66 / 89,12) und Pin 6 (RX_N, 180,66 / 91,66), Abstand je 0,41 mm, und 2,6 mm ohne GND auf In1. Bei 100BASE-TX ist das ohne Wirkung. S7 ist erfüllt: keine leitende Verbindung, Schirm zu GND 1,5 mm auf allen Lagen. 0,41 mm ist die engste Stelle am Schirm, die Buchse selbst gibt zwischen Pin 8 und Pin 6 nur 1,04 mm vor. C1215 (1 nF) begrenzt die Schirmspannung bei 8 kV Kontaktentladung rechnerisch auf etwa 1 kV. Empfehlung: so lassen. Bei einer Prüfung der Störfestigkeit am Schirm diese Stelle beobachten. |
| R2-Q2 | **Referenzhöhe 0,8 mm: annehmbar als begründete Ausnahme.** JLCPCB schreibt: Zeichen unter 1,0 mm Höhe und unter 0,15 mm Strichbreite sind nicht erkennbar (Seite PCB Capabilities, Abschnitt Legend, Abruf 2026-12-24). Der Strich hält die Grenze, die Höhe nicht. Folge: Referenzen können schlecht lesbar sein. Gründe: Referenzen tragen keine Funktion und keine Sicherheitsangabe. Alle Funktionstexte, Grenzwerte und Polzeichen sind mindestens 1,0 mm hoch. JLCPCB bestückt nach der Bestückungsdatei. Auflage: Die Bestückungszeichnung gehört in das Fertigungspaket und in die Inbetriebnahme und muss lesbar sein. Diese Auflage ist seit Runde 4 erfüllt: Die Zeichnung zeigt alle 370 bestückten Teile mit lesbarer Referenz (F-32 behoben, F-37 und F-38 in Runde 5 umgesetzt). |

### 2.3 Liste zu Q4: Was bleibt für Luis

| Nr. | Art | Punkt |
|---|---|---|
| 1 | prüfen, **Pflicht** | Vorschau von JLCPCB nach dem Hochladen von Stückliste und Bestückungsdatei, vor dem Bestellen: Drehung aller 160 Teile gegen `mux-v2_drehpruefung.csv`, Spalte „Pin 1 liegt“. Zuerst die 97 Teile mit einem Eintrag in „passt auch gedreht um“. Bei den 9 SMA-Buchsen zählt „Merkmal Koerper“: Die Buchse zeigt nach oben über die Kante. Der rote Punkt der Vorschau ist laut JLCPCB ein Lagezeichen und nicht sicher Pin 1. Im Zweifel mit dem Zeichen im Bestückungsdruck vergleichen (F-43). Bei einer Abweichung `drehkorrekturen.csv` ändern und das Paket neu erzeugen |
| 2 | prüfen, **Pflicht** | In derselben Vorschau die Lage der 38 bedrahteten Teile und von Q601, Q701. Bei J601, J701, J801 besonders, dort zählen nur 2 der 4 Pads zur Mitte |
| 3 | prüfen | Seriennummer: Optionen wie in den Bestellhinweisen setzen (Code und Nummer, Lage vorgeben, nicht „Remove Mark“). In der Produktionsdatei von JLCPCB (Lage `qrt`) prüfen, dass Code und Nummer im weißen Feld bei (186 bis 194 / 112 bis 120) liegen. Der Wortlaut der Optionen im Formular ist nicht geprüft |
| 4 | prüfen | Produktionsdatei von JLCPCB vor der Freigabe ansehen: Lagenfolge L1 bis L4, Vias abgedeckt, Umriss 200 × 140 mm |
| 5 | prüfen | Bestand aller 96 Teilenummern am Bestelltag. Der Stand in den Bestellhinweisen beruht beim Bestand von JLCPCB auf dem Katalogabzug vom 26.10.2026 (F-43) |
| 6 | prüfen | Ob JLCPCB alle 38 bedrahteten Teile lötet, sonst selbst löten |
| 7 | prüfen | Geprüft ist der Entwurf `fertigung_probe9/`. Nach jedem neuen Lauf von `fertigung.py`: Die Gerber- und Bohrdateien müssen bis auf die Datumszeilen gleich bleiben, Stückliste und Bestückungsdatei bytegleich |
| 8 | entscheiden | Freigabe Gate 6 |
| 9 | entscheiden | Oberfläche ENIG (Kosten) |
| 10 | entscheiden | Menge: 5 Leiterplatten, davon 2 bestückt |
| 11 | entscheiden | Impedanzkontrolle: Aufpreis und Toleranz. Antwort, falls JLCPCB Breiten ändert |
| 12 | entscheiden | Gebühren für 52 Extended-Teilenummern |
| 13 | entscheiden | Bestätigung der Bauteillage durch JLCPCB („Confirm Parts Placement“) wählen: empfohlen |
| 14 | entscheiden | Annahme der Abweichung A8 (F-28) und des Umrisses 200 × 140 mm (A5, L6). Risiko R-05 an K801 |
| 15 | entscheiden | F-29: Herunterladen der 9 fehlenden Datenblätter erlauben, vor Gate 6 ergänzen |
| 16 | zur Kenntnis | Hingenommen mit Grund: F-13 (A9), F-17 bis F-20, Referenzhöhe 0,8 mm (F-24, R2-Q2), LAN_RX_P 0,41 mm neben Schirmstift 8 (R2-Q1), 2,8 mm von LAN_TX_P auf L4 |
| 17 | zur Kenntnis | Hinweise F-42 und F-43. Keiner hält die Bestellung auf |
| 18 | am Muster | Messungen zu E3, E8, D5 (T09), M5 (T12), M6 (T13), M9, Kontaktwiderstand bei µA (T11), Erwärmung der BSP149, Lesbarkeit der Referenzen mit 0,8 mm |

## 3. Fertigungsdaten

### 3.1 Prüfergebnis

Zeilen ohne Zusatz stammen aus Runde 3, Zeilen mit „Runde 4“ aus Runde 4. Alle gelten weiter: Gerber und Bohrdaten sind bis auf die Datumszeilen gleich, Stückliste und Bestückungsdatei bytegleich mit Runde 4 (Grundprüfungen).

| Prüfung | Ergebnis |
|---|---|
| Stückliste gegen Schaltplan (eigener Export der Stückliste aus dem Schaltplan) | 370 Teile in 96 Zeilen mit 96 Teilenummern. Je Referenz stimmen Teilenummer, Herstellernummer, Bauform und Basic/Extended: 0 Abweichungen. Kein Teil ist als „nicht bestücken“ markiert. Keine Teilenummer trägt zwei Werte, außer bei den 9 SMA-Buchsen, deren Wert der Funktionstext ist |
| Stückliste gegen Platine | Teilenummer, Wert und Bauform der Platine gleich Schaltplan: 0 Abweichungen. Nicht in Stückliste und Bestückungsdatei: FID1 bis FID3, H1 bis H4, JP601, JP602, JP701, JP702, JP801 und 43 Testpunkte. Das stimmt mit den Bestellhinweisen |
| Stückliste gegen Katalog | Alle 96 Teilenummern stehen im örtlichen Katalogabzug (Stand 2026-10-26). Herstellernummer gleich, nur die Schreibweise bei C116963 weicht ab („G5LE-14 DC5“ gegen „G5LE-14 5VDC“). Gehäuse passt bei allen zur Bauform. 44 Basic, 52 Extended wie in der Stückliste. Bestand im Abzug bei allen über dem Bedarf für 2 Platinen. Der Tagesbestand ist nicht geprüft |
| Bestückungsdatei gegen Platine (Runde 4) | 370 Zeilen, dieselben Referenzen wie die Stückliste, alle „Top“. 332 SMD, 38 bedrahtet. X = Mitte der nummerierten Pads − 40, Y = −(Mitte − 30): 0 Abweichungen. Winkel = Winkel aus KiCad + Korrektur: 0 Abweichungen. Gegenüber Runde 3 sind genau 30 Lagen (Abschnitt 3.4) und 75 Winkel (Abschnitt 3.2) geändert. Nullpunkt und Richtung der Achsen sind dieselben wie in Gerber und Bohrdaten |
| Pastenlage gegen Bestückung | Alle 1133 Blitze in F.Paste liegen auf Pads bestückter Teile. Keine Paste an nicht bestückten Teilen, keine auf der Unterseite |
| Bohrdaten gegen Platine | PTH 3454 Bohrungen: 0,3 mm 2366, 0,4 mm 862, 0,5 mm 32, 0,89 mm 8, 1,0 mm 70, 1,02 mm 4, 1,2 mm 4, 1,3 mm 20, 1,4 mm 70, 1,63 mm 2, 1,9 mm 12, 3,2 mm 4. NPTH 2 × 3,25 mm (Zapfen der LAN-Buchse). Je Durchmesser und Lage gleich den Vias und Pads der Platine, größte Abweichung 0,0007 mm. Keine Langlöcher. Jede durchkontaktierte Bohrung hat Kupfer auf F.Cu. Metrisch, absolut, gleicher Nullpunkt wie die Gerber |
| Gerber-Lagen | 11 Lagen: `.gtl` (L1), `.g1` (L2, In1), `.g2` (L3, In2), `.gbl` (L4), `.gts`, `.gbs`, `.gto`, `.gbo`, `.gtp`, `.gbp`, `.gm1`. Die Lagenangabe in jeder Datei stimmt, alle Kupferlagen positiv. Umriss 200,0 × 140,0 mm. Format 4.6 in mm, mit X2-Angaben |
| Netze in den Gerbern | Siehe Grundprüfungen: 1330 Pins, 0 Abweichungen zum Schaltplan |
| Prüfnachweise im Paket (Runde 5) | `drc.json` 0 / 0 / 0 (vom 2026-12-24 05:52). `serial_mark.json` und `mounting_holes.json` bestanden, je mit der Prüfsumme der Platine. Vias in Paste und Druckprüfung laufen als Tor in `fertigung.py` Zeile 22, ihr Ergebnis liegt nicht als Datei im Paket. Die Druckprüfung habe ich mit einer Kopie selbst laufen lassen: kein Fund |

### 3.2 Drehkorrekturen in der Bestückungsdatei

Winkel in der Datei = Winkel aus KiCad + Korrektur, beide gegen den Uhrzeigersinn positiv. Das ist die Lesart der zwei Tabellen von Anwendern: Quelle A `cpl_rotations_db.csv` aus JLCKicadTools, Quelle B `transformations.csv` aus Fabrication-Toolkit (beide in Runde 3 gelesen). Kein Wert ist an der Vorschau von JLCPCB geprüft. Der Beleg für SOT-23 liegt seit Runde 5 in `fertigung/drehkorrekturen_beleg.md`. Seine Angaben zur Bibliothek von EasyEDA konnte ich nicht nachprüfen. Muster und Winkel sind gegenüber Runde 4 unverändert, neu ist die Spalte `belegt_fuer`.

| Muster | Teile | Stück | Korrektur | Stand laut Datei | Quelle A | Quelle B | Bemerkung |
|---|---|---|---|---|---|---|---|
| `^CP_Elec_` | C902, C906 (6,3 × 7,7), C904 (10 × 10,5) | 3 | 180 | vermutet | 180 | 180 | Gepolt. Passt um 180° gedreht auf die Pads |
| `^SOT-223` | Q101, Q102, Q201, Q202, Q301, Q302, Q401, Q402 | 8 | 180 | vermutet | 180 | 180 | |
| `^SOT-23(_Handsoldering)?$` | D101, D201, D301, D401 (C408389), Q602, Q702, Q1001, Q1002 (C20917), D102, D202, D302, D402 (C145516), D506 (C2500), Q603, Q703 (C53444) | 15 | 180 | belegt für C408389 und C20917 (8 Teile), vermutet für die übrigen 7 | 270 | 180 | Die Quellen widersprechen sich, der Beleg stützt 180 |
| `^SOT-23-[568]` | U101, U201, U301, U401, U503 (SOT-23-6) | 5 | 180 | vermutet | 270 | 180 | Die Quellen widersprechen sich. Passt um 180° gedreht auf die Pads |
| `^SOIC-` | U501, U502, U1004, U1002, U1005, U1006, U1003, U1101 bis U1106 | 13 | 270 | vermutet | 270 | 270 | Passt um 180° gedreht auf die Pads |
| `^TSSOP-` | U601, U701 | 2 | 270 | vermutet | 270 | 270 | wie oben |
| `^LQFP-` | U1201 | 1 | 270 | vermutet | 270 | 270 | Passt in allen 4 Lagen auf die Pads |
| `Relay_DPDT_Omron_G6K-2F-Y` | K101 bis K105, K201 bis K205, K301 bis K306, K401 bis K406, K501 bis K506 | 28 | 270 | vermutet | 270 | kein Eintrag | Passt gedreht nicht auf die Pads |

Summe: 75 Teile mit Korrektur, 31 × 180° und 44 × 270°. Stand in der Prüfliste: 8 belegt, 67 vermutet. 295 Teile ohne Korrektur: 85 davon stehen in der Prüfliste („keine Angabe“), 210 haben keine Richtung. Die Winkel in der Bestückungsdatei sind dieselben wie in Runde 4.

### 3.3 Prüfliste `mux-v2_drehpruefung.csv`

Stand Runde 5. Die Liste hat 15 Spalten, neu sind „Merkmal Koerper“ und „passt auch gedreht um“.

| Prüfung | Ergebnis |
|---|---|
| Auswahl | 160 Zeilen: 38 bedrahtete Teile, 75 Teile mit Korrektur, 47 weitere SMD-Teile mit Richtung (34 Dioden, 7 LEDs, Q601, Q701, U603, U703, Y1201, SW1001). Nicht in der Liste: 121 Widerstände, 79 Kondensatoren in 0603, 0805 und 1206 (Symbol C, ungepolt), 7 Sicherungen, 2 Ferrite, 1 Drossel. Darunter ist kein gepoltes Teil |
| „Pin 1 liegt“ | Richtung von Pad 1 gegen die Mitte der nummerierten Pads, Ansicht von oben. Eigene Rechnung aus pcbnew: 160 von 160 gleich. 151 Zeilen nennen eine Richtung: 32 links, 15 rechts, 11 oben, 18 unten, 13 oben links, 26 oben rechts, 19 unten links, 17 unten rechts. 9 Zeilen nennen „in der Mitte“, das sind die SMA-Buchsen. Gegenüber Runde 4 sind nur diese 9 Felder geändert. Die Lage von Pin 1 war in Runde 4 zusätzlich aus den Pad-Angaben in F.Cu (Gerber) bestätigt |
| „Merkmal Koerper“ (neu) | Lage der Mitte des F.Fab-Umrisses gegen die Mitte der nummerierten Pads, genannt ab 0,7 mm Versatz. Eigene Rechnung: 160 von 160 gleich. 20 Zeilen sind gefüllt: 9 SMA-Buchsen „nach oben (4.2 mm)“, J601, J701, J801 „nach unten (8.6 mm)“, U602, U702 „nach oben (2.1 mm)“, J1201 „nach rechts (2.2 mm)“, die 5 Relais G5LE „nach oben“, „nach unten“ oder „nach rechts“ (1.6 mm). 140 Zeilen sind leer, jede von ihnen nennt eine Richtung in „Pin 1 liegt“ |
| „passt auch gedreht um“ (neu) | Das Skript dreht alle Pads um 90°, 180° und 270° um die Mitte der nummerierten Pads und prüft, ob jedes Pad wieder auf einem Pad liegt (Lage auf 0,15 mm, Größe auf 0,3 mm). Eigene Rechnung mit Pad-Flächen und Bohrungen: 160 von 160 gleich. 87 Zeilen „180“, 10 Zeilen „90/180/270“ (U1201 und die 9 SMA-Buchsen), 63 leer. Bei 17 bedrahteten Teilen ist Pad 1 eckig und die anderen Pads rund: C601, C701, J103, J203, J303, J403, J501, J502, J602, J603, J702, J703, J802, J901, J902, U602, U702. Lage und Bohrung sind deckungsgleich, die Padform nicht. Das Skript zählt sie als passend, das ist richtig |
| Eindeutigkeit | Bei jedem der 97 Teile ändert jede passende Drehung das Wort in „Pin 1 liegt“ oder in „Merkmal Koerper“. 0 Ausnahmen |
| „Pin 1 ist“ | „Kathode“ bei 41 Dioden und LEDs mit 2 Pads: Im Schaltplan heißt Pin 1 bei allen K (Symbole D, D_Schottky, D_Zener, LED). Die Schutzdioden SMAJ5.0A, SMBJ28A, SMCJ12A und SMCJ33A sind einseitig, die Angabe gilt auch dort. „Plus“ bei C601, C701, C902, C904, C906: Pad 1 ist Plus, die Netze sind PA_F, PB_F, V24_D, +24V_F und +5V |
| Netz, Winkel, Korrektur, Stand, Abstand, „bedrahtet“ | 0 Abweichungen in 160 Zeilen. Stand: 8 belegt, 67 vermutet, 85 keine Angabe |
| Grobes Soll | U601, U701 „unten“ (genau: unten links). U603, U703 „rechts“ (genau: unten rechts). SW1001 hat zwei Pads „1“ (oben links und oben rechts), genannt ist das linke |
| Leeres Soll | Keines mehr (F-41 behoben). `fertigung.py` Zeile 60 bricht ab, wenn einem Teil Richtung und Körpermerkmal fehlen |
| Punkte in der Bestückungszeichnung gegen die Liste | 151 Punkte: alle Zeilen außer den 9 SMA-Buchsen. Kein Widerspruch zum Soll. Bei J601, J701 und J801 sitzt der Punkt am Umriss, 3,8 mm vom Pad 1, weil das Skript den Punkt auf den Umriss begrenzt (`zeichnung.py` Zeile 72). Bei U603 und U703 sitzt er 1,25 mm vom Pad 1 |

Teile der Liste, die um 180° gedreht auf dieselben Pads passen. Ein Fehler fällt dort nur am Zeichen für Pin 1 oder an der Richtung des Körpers auf. In Runde 5 mit Pad-Flächen und Bohrungen nachgerechnet, gleich der Spalte „passt auch gedreht um“:

| Gruppe | Teile | Stück |
|---|---|---|
| Elkos | C902, C904, C906 (SMD), C601, C701 (bedrahtet) | 5 |
| Dioden und LEDs mit 2 Pads | D_SMA 4, D_SMB 1, D_SMC 10, D_SOD-123 15, D_SOD-123F 4, LED 7 | 41 |
| ICs mit zwei Pinreihen | SOIC 13, TSSOP-8 2, SOT-23-6 5, SMDIP-4 2 | 22 |
| IC mit vier Pinreihen | U1201 (auch um 90° gedreht) | 1 |
| Wandler | U602, U702 | 2 |
| Steckverbinder und Klemmen | J103, J203, J303, J403, J603, J703, J802, J501, J502, J602, J702, J901, J902 | 13 |
| SMA-Buchsen | J101, J102, J201, J202, J301, J302, J401, J402, J503. Passen auch um 90° gedreht. Merkmal: Körper ragt nach oben | 9 |
| Bei 180° ohne Folge | J1001, J1002 (Buchsenleisten), Y1201 (Quarz), SW1001 (Taster) | 4 |

Zusammen 97 Teile. Die übrigen 63 passen gedreht nicht auf die Pads, ein Fehler um 180° ist dort sofort sichtbar: SOT-23, SOT-223, TO-263-2, die 28 Relais G6K, die 5 Relais G5LE, U901, J1201 und J601, J701, J801 (XT30PW-M).

### 3.4 Lage: Mitte der Pads statt Anker

Die Bestückungsdatei nennt jetzt die Mitte der nummerierten Pads. Bei 340 Teilen ist das der Anker des Footprints. Bei 30 Teilen liegt die Mitte neben dem Anker. Das sind dieselben 30 Teile wie in Runde 3.

| Bauform | Teile | Stück | Abstand Anker zur Mitte in mm |
|---|---|---|---|
| PinSocket_1x20_Pico | J1001, J1002 | 2 | 24,13 |
| Klemme 4-polig | J501 | 1 | 7,62 |
| G5LE-1 | K601, K602, K701, K702, K801 | 5 | 7,10 |
| HR911105A | J1201 | 1 | 6,22 |
| B0512S-1WR3 | U602, U702 | 2 | 3,81 |
| XH-4A | J103, J203, J303, J403 | 4 | 3,75 |
| Klemme 2-polig | J502, J602, J702, J901, J902 | 5 | 2,54 |
| Elko radial 13 mm | C601, C701 | 2 | 2,50 |
| XT30PW-M | J601, J701, J801 | 3 | 2,50 (nur die Pads 1 und 2. Mit den zwei Pads ohne Nummer wären es 5,59 wie in Runde 3) |
| XT30UPB-F | J603, J703, J802 | 3 | 2,50 |
| TO-263-2 (SMD) | Q601, Q701 | 2 | 1,88 |

Welche Mitte JLCPCB je Teil ansetzt (Pads oder Gehäuse), ist nicht belegt. In der Vorschau prüfen, Bestellhinweise Schritt 5.

## 4. Anforderungen

Spalte „Stand“: erfüllt / nicht erfüllt / erst am Muster prüfbar. „Firmware“ heißt: Die Platine stellt die Mittel bereit, der Rest ist nicht Gegenstand dieser Prüfung. Geändert gegenüber Runde 1: E12, M4, M5, D1, D2, D3, D5, S7, L2, L4, L8, T1, T2. In Runde 3 geändert: S10, L8, T1. In Runde 4 und 5 ist keine Zeile geändert.

| ID | Stufe | Stand | Beleg |
|---|---|---|---|
| E1 | MUSS | erfüllt | G6K-2F-Y schaltet 60 V DC und 1 A. Signalleitungen 0,33 mm und 1,0 mm. Abstände der Klassen RF50 und DMM 0,2 mm unter Lack. |
| E2 | MUSS | erfüllt | 28 × G6K-2F-Y, monostabil. Stromlos endet die Kette K1 → K2 → K4 → K5 am offenen Ruhekontakt von K5. |
| E3 | MUSS | erfüllt (Rechnung), Messung am Muster | Kupfer 56 bis 125 mΩ (`pdn.txt`), Kontakte höchstens 300 mΩ, Prüfspitzen 3 und 4 höchstens 350 mΩ. Summe im ungünstigsten Fall 475 mΩ, Reserve 25 mΩ. |
| E4 | MUSS | erfüllt | Prüfspitze 2: K201. Prüfspitzen 3 und 4: K301 + K503, K401 + K502. Prüfspitze 1: K101 + K501. |
| E5 | SOLL | erfüllt | K101 Pol 2: COM = SC1_K, NC über R101 49,9 Ω an GND. Ebenso K201 bis K401. |
| E6 | SOLL | erfüllt | K102, K103 (und K506): Pins 3/6, 2/7, 4/5 je parallel. |
| E7 | MUSS | erfüllt | DMM_HI, DMM_LO, SENSE_HI, SENSE_LO ohne Verbindung zu GND. Nur K506 legt DMM_LO_P über F502 an GND. |
| E8 | MUSS | erst am Muster prüfbar | F501 und Brücke D501 bis D504 mit D505: sperrt bis ±12 V, klemmt bei etwa ±15,6 V. Messung T18 steht aus. |
| E9 | MUSS | erfüllt | Schirme J101 bis J402 und J503 an GND. Ein Netz GND für SGND und Logik. |
| E10 | MUSS | erfüllt | J502 „DUT-GND“, beide Pins an GND, getrennt von PGND. |
| E11 | MUSS | erfüllt | PGND eigenes Netz, 3,0 mm zu GND, JP801 offen, R802 10 kΩ parallel. |
| E12 | MUSS | erfüllt | F601, F701, F801. SMCJ33A an allen Leistungseingängen. LEDs mit Funktionstext (F-06 behoben). |
| M1 | MUSS | erfüllt | R603/R703 10 mΩ, 1 %, 3 W. Messleitungen 0,2 mm von innen an die Pads. INA240A1, REF an GND. |
| M2 | MUSS | erfüllt | Beide Eingänge von U601/U701 liegen an PA_S und PA_M, also vor dem 10-Ω-Shunt. |
| M3 | MUSS | erfüllt | An PA_OUT/PB_OUT hängen nur K602/K702, D603/D604, R606/R608, R610 und die Ausgangsbuchse. |
| M4 | MUSS | erfüllt | 4 × 10 Ω, 0,1 %, beide Stränge über Flächen angebunden (F-12 behoben). |
| M5 | MUSS | erfüllt, Schwelle am Muster messen | LM393 → 74HC74 → Q602/Q702 ohne Firmware bei 0,49 A. GP26/GP27 über 10 kΩ entkoppelt (F-14 behoben). F-18 in T12. |
| M6 | MUSS | erst am Muster prüfbar | IRFS7537, Gate-Widerstand 18 kΩ, mit JP601/JP602 wählbar. Rechnung in `sw.txt`, Messung T13. |
| M7 | MUSS | erfüllt | C601/C701 1000 µF, 50 V. Entladung 4,8 kΩ. J602/J702 für den Zusatzkondensator. |
| M8 | MUSS | erfüllt | R604/R704 49,9 Ω in Reihe, Bezug GND. |
| M9 | MUSS | erfüllt (Rechnung), Messung am Muster | Ungünstigster Fall 1,18 V bei 5 A, typisch 0,3 V. T14. |
| M10 | SOLL | erfüllt (Rechnung) | 2 Stufen je 10-fach, Bandbreite laut SPICE 1,16 MHz. T17. |
| D1 | MUSS | erfüllt mit Abweichung A8 | VT_REF 0,254 V, 120 Ω im Begrenzer statt 100 Ω, Strom höchstens 2,1 mA. Siehe F-28. |
| D2 | MUSS | erfüllt mit Abweichung A8 | SN74LVC1G3157 je Prüfspitze: Ruhe = GND (Abschluss über 120 Ω), aktiv = VTEST. |
| D3 | MUSS | erfüllt, Zahlen geändert | MCP3208 CH0 bis CH3 über 22 kΩ + 1 kΩ + 10 nF, Zeitkonstante 0,23 ms. Neue Werte 127 / 122 / 92 mV (architecture.md). |
| D4 | MUSS | Firmware | – |
| D5 | MUSS | erfüllt (Rechnung), Messung am Muster | 16,6 mA bei Vth −2,1 V, 18,8 mA warm, Grenze 20 mA. Dauerfest: R103 40 mW an 250 mW, BSP149 0,46 W. T09. |
| D6 | SOLL | erfüllt | U503 schaltet +3V3 über R513 1 kΩ. Nach dem Start 0,25 V. |
| S1 | SOLL | erfüllt, Abweichung A1 | Pico 2 H auf Buchsenleisten, W5500 auf der Platine. |
| S2 | MUSS | erfüllt | TPIC6B595 mit Klemmung 50 V. K602/K702 zusätzlich D610/D710 mit Z-Diode. |
| S3 | MUSS | erfüllt | R1009 hält G# hoch. Q1001 und Q1002 in Reihe. Ohne Pico bleibt alles aus. |
| S4 | MUSS | erfüllt (Hardware) | SER_OUT über 10 kΩ/18 kΩ an GP6. |
| S5 | MUSS | Firmware | Watchdog ist jetzt Pflicht 2 in architecture.md. |
| S6 | MUSS | erfüllt | J902 (Öffner) zwischen +5V und VCOIL. VCOIL speist Spulen, Optokoppler und U602/U702. |
| S7 | MUSS | erfüllt | SHIELD_LAN nur über C1215 (1 nF, 2 kV) an GND, 1,5 mm zu GND auf allen Lagen, kein GND auf F.Cu und B.Cu unter der Buchse. Engste Stelle 0,41 mm zu LAN_RX_P (R2-Q1). T19. |
| S8 | MUSS | erfüllt, Abweichung A3 | URB2405YMD-20WR3. F901 2 A träge, D901 SS54, D902 SMBJ28A. GND24 3,0 mm zu allen anderen Netzen. |
| S9 | MUSS | erfüllt | SW1001 an RUN, D1002 an GP0, Testpunkte für 5 V, VCOIL, VTEST, GND. |
| S10 | SOLL | erfüllt | J103 bis J403: Legende stimmt mit den Pins (1 5V, 2 SW, 3 RSV, 4 GND). Runde 3: Legenden frei, F-25 behoben. |
| S11, S12 | MUSS | Firmware | – |
| L1 | MUSS | erfüllt | JLC04161H-7628, 1,6 mm. In1 ist GND, unter der Leistungszone PGND, unter dem 24-V-Eingang GND24. |
| L2 | SOLL | erfüllt mit Abweichung A9 | Oszilloskop-Wege 0,33 mm auf F.Cu ohne Via. Generator 0,5 mm, etwa 42 Ω. |
| L3 | MUSS | erfüllt | Netz PROBEn je 6,0 mm von der Buchse bis K1. |
| L4 | MUSS | erfüllt | Leistungszone unten links. Spalt 3,0 mm auf allen Lagen, als DRC-Regel. |
| L5 | MUSS | erfüllt (Rechnung) | Wie Runde 1, Leistungsflächen unverändert. T15. |
| L6 | SOLL | Abweichung A5 | 200 × 140 mm. Freigabe des Umrisses durch den Nutzer steht laut README aus. |
| L7 | MUSS | erfüllt | H1 bis H4 durchkontaktiert an GND. Im Kreis Ø 6,4 mm kein anderes Kupfer. |
| L8 | MUSS | erfüllt | Alle 26 Buchsen tragen Gerät, Kanal und Grenzwerte. Polzeichen stimmen. Runde 3: F-25 und F-27 behoben, am Gerber geprüft. |
| L9 | MUSS | erfüllt, Abweichung A4 | Eingänge XT30PW-M an der Kante, Ausgänge XT30UPB-F. |
| T1 | MUSS | erfüllt laut Nachweis, Stichprobe bestätigt | `bestand.csv` (115 Zeilen, 96 Teilenummern). 3 Teile selbst abgefragt. Kleinste Reichweite BSP149 mit 340 Stück für 42 Platinen. Runde 3: alle 96 Teilenummern im Katalogabzug vom 2026-10-26 gefunden, Herstellernummer, Gehäuse und Basic/Extended stimmen. Tagesbestand offen. |
| T2 | MUSS | erfüllt | F-03 behoben. Bestelloption steht in `bestellhinweise.md`. |
| T3 | MUSS | erfüllt | Siehe L7. `mounting_holes.json` bestanden. |
| T4 | MUSS | erfüllt | 43 Testpunkte, alle auf B.Cu. `probe_access.json` bestanden. |
| T5, T6 | SOLL | erfüllt | Alle Bauteile oben, unten nur Testpunkte. Kleinste Bauform 0603. |

## 5. Prüffragen R1 bis R8, bekannte Punkte, Befunde aus dem Design-Review

### Prüffragen aus Runde 1, Stand Runde 5

| Nr. | Antwort |
|---|---|
| R1 | Ja. Alle MUSS-Anforderungen sind erfüllt oder erst am Muster oder in der Firmware prüfbar. D1 und D2 mit Abweichung A8. |
| R2 | Ja. Bohrungen aller 11 bedrahteten Bauformen passen jetzt zum Datenblatt (`design/bohrungen.md`, selbst nachgemessen für U602, U702, U901, K601, J103, J603). Pinbelegung unverändert, siehe Abschnitt 5. |
| R3 | Ja, unverändert. Leistungsflächen und Engstellen wie in Runde 1. |
| R4 | Kelvin am 10-mΩ-Shunt richtig. 10-Ω-Shunt jetzt symmetrisch angebunden. Über den Spalt PGND/GND laufen dieselben 30 Netze aus den erlaubten Gruppen. Kein 50-Ω-Netz, kein LAN-Netz und kein SPI-Netz kreuzt einen Spalt. |
| R5 | Unverändert. ±30 V an PROBE: Strom jetzt höchstens 18,8 mA gerechnet. |
| R6 | LAN wie Runde 1. Neu: kein Kupfer auf F.Cu und B.Cu unter der Buchse, RX_P 2,6 mm über der Freistellung von Pin 8 (R2-Q1). 50-Ω-Wege unverändert. Kern jetzt mit εr 4,6 in der Platinendatei. |
| R7 | Platine fertigen: ja. Bestücken: ja, nach der Pflichtprüfung der Drehlage in der Vorschau von JLCPCB (Abschnitt 3.2 und 3.3, Liste 2.3 Zeile 1 und 2). Messen: ja. |
| R8 | Runde 4: kein falsch platzierter, beschädigter oder verwechselbarer Text (F-25 bis F-27 und F-30 behoben). Es fehlt kein Funktionstext. 71 Referenzen sind ausgeblendet (P2), alle bestückten Teile stehen in der Bestückungszeichnung. |

### Bekannte Punkte

| Nr. | Entscheidung | Begründung |
|---|---|---|
| P1 | angenommen | BYP_EN_A/B sind statisch. Jetzt mit R1021/R1022. |
| P2 | angenommen, Auflage erfüllt | Runde 4: 71 Referenzen ausgeblendet. Die Bestückungszeichnung zeigt alle 370 bestückten Teile und die Lötbrücken JP601, JP602, JP701, JP702, JP801 mit Referenz (F-32 behoben). |
| P3 | angenommen | 7,6 bis 9,5 cm² je Paar. Zonen unverändert. |
| P4 | angenommen | TX 12,0/14,8 mm, RX 3,4/9,8 mm. Bei 100BASE-TX unkritisch. |
| P5 | angenommen | DRC mit Schaltplanabgleich ohne Meldung. |
| P7 | angenommen | Abstände jetzt 3,0 mm, als DRC-Regel. |

### Befunde aus dem Design-Review

| Nr. | Entscheidung | Begründung |
|---|---|---|
| R-05 | angenommen als Risiko, Entscheidung bleibt beim Nutzer | K801 schaltet höchstens Nennlast. Auflage Firmware: nur stromlos schalten (Pflicht 5). |
| R-06 bis R-11 | angenommen | Wie Runde 1. |
| R-12 | nicht geprüft | Für den Eigengebrauch nicht sperrend. |
| R-13 | bestätigt behoben | F-01, F-02, dazu XH-4A, XT30UPB-F und G5LE. |
| R-14 | bestätigt behoben | F-03. |
| R-15 | bestätigt behoben | F-04, Rest siehe R2-Q1. |
| R-16 | bestätigt behoben | F-05, Messung T09 steht aus. |
| R-17 | bestätigt behoben | F-07, F-08. |

## 6. Pin-Prüfliste

Quelle der Netze: Netzliste aus dem Schaltplan (kicad-cli) und Pad-Netze der Platine (pcbnew). Geändert gegenüber Runde 1 sind nur die Zeilen mit „Runde 2“. Die Padlage aller geänderten Footprints ist gleich geblieben (Vergleich Pad für Pad mit der Platine aus Runde 1). In Runde 3 bis 5 ist kein Footprint, kein Pad und kein Pad-Netz geändert, die Liste gilt unverändert.

| Teil | Geprüft gegen | Ergebnis |
|---|---|---|
| G6K-2F-Y (alle 28) | Omron-Datenblatt | in Ordnung: 1/8 Spule, 3/6 COM, 2/7 NC, 4/5 NO |
| G5LE-14 (K601, K602, K701, K702, K801) | Omron-Datenblatt, Ansicht von unten | in Ordnung: 1 COM, 2/5 Spule, 3 NO, 4 NC. Runde 2: Bohrung 1,4 mm (Zeichnung 1,3 +0,2) |
| URB2405YMD-20WR3 (U901) | DEXU-Datenblatt | in Ordnung. Runde 2: Bohrung 1,3 mm |
| B0512S-1WR3 (U602, U702) | EVISUN-Datenblatt | in Ordnung (1 −Vin, 2 +Vin, 3 0 V, 4 +Vo). Runde 2: Bohrung 1,0 mm |
| LTV-817S (U603, U703) | Lite-On-Datenblatt | in Ordnung |
| INA240A1PW (U601, U701) | TI SBOS808 | in Ordnung |
| IRFS7537 (Q601, Q701) | Infineon-Datenblatt | in Ordnung: 1 G, Fahne D, 3 S |
| AO3400A (Q602, Q702, Q1001, Q1002) | AOS-Datenblatt | in Ordnung: 1 G, 2 S, 3 D |
| BSP149 (Q101 bis Q402) | Infineon-Datenblatt | in Ordnung: 1 G, 2 und Fahne D, 3 S |
| MMBT3906 (Q603, Q703) | übliche Belegung SOT-23, Datenblatt fehlt (F-29) | in Ordnung |
| BAV99, BAV199, BAT54S | übliche Reihenbelegung SOT-23, Datenblatt fehlt (F-29) | in Ordnung |
| SN74LVC1G3157 (U101 bis U401, U503) | TI-Datenblatt | in Ordnung |
| MCP3208 (U1003) | Microchip DS21298 | in Ordnung |
| TPIC6B595 (U1101 bis U1106) | TI SLIS032 | in Ordnung |
| 74AHCT125 (U1002) | Datenblatt 74HCT125 (gleiche Belegung) | in Ordnung |
| 74HC74 (U1005, U1006) | Nexperia-Datenblatt | in Ordnung, Versorgung +3V3, Runde 2: Pin 5 und 9 über R1021/R1022 an GP26/GP27 |
| LM393 (U1004) | onsemi-Datenblatt | in Ordnung |
| OPA2365 (U501), TLV9062 (U502) | TI-Datenblätter | in Ordnung |
| W5500 (U1201) | WIZnet-Datenblatt und Referenzschaltung | in Ordnung |
| HR911105A (J1201) | Hanrun-Datenblatt | in Ordnung: 1 TD+, 2 TD−, 3 RD+, 4/5 Mittelanzapfungen, 6 RD−, 8 und Laschen an SHIELD_LAN |
| Quarz X322525MOB4SI (Y1201) | YXC-Datenblatt | in Ordnung |
| Pico 2 H (J1001, J1002) | Raspberry-Pi-Datenblatt | in Ordnung, nicht gespiegelt, USB zur rechten Kante. Runde 2: Buchsenleiste 8,5 mm hoch, Bohrung 1,0 mm für Stift 0,64 × 0,40 mm |
| XT30PW-M (J601, J701, J801) | AMASS-Zeichnung | in Ordnung: Pad 1 = „−“ = PGND |
| XT30UPB-F (J603, J703, J802) | AMASS-Zeichnung, Runde 2: Lochbild | in Ordnung: Raster 5,00 mm, Bohrung 1,9 mm, Pad 1 = „−“ = PGND an der abgeschrägten Seite |
| WJ500V-5.08 (6 Klemmen) | Datenblatt WJ500V | Pins und Bohrung in Ordnung, Körper siehe F-17 |
| BWSMA-KWE-Z001 (9 × SMA) | Datenblatt, Lochbild | in Ordnung |
| XH-4A (J103 bis J403) | Runde 2: Zeichnung XH-4A, Netze gegen Legende | in Ordnung: Raster 2,5 mm, Bohrung 1,0 mm, 1 = 5 V, 4 = GND |
| Elkos C601, C701 | Datenblatt ERG | in Ordnung, Pad 1 = Plus |
| Elkos C902, C904, C906 | Runde 2: Typbezeichnung (RVT50V100M6X8, EEEFT1H331AP, RVT1A471M0607) | Polung in Ordnung, Baugröße passt zum Footprint, Maßzeichnung nicht im Ordner |
| Dioden, Z-Dioden, LEDs | Pad 1 = Kathode gegen die Netze | in Ordnung |
| Generator-Klemmung D501 bis D505 | Netze | in Ordnung |
| Sicherungen F601, F701, F801, F901, F501/F502, F902 | Datenblätter 0452, RF1334, 24E1630A | Footprint in Ordnung. Runde 2: F601 ist träge, 250 V, 6,3 A |

## 7. Nicht geprüft

| Punkt | Grund |
|---|---|
| Drehlage und Lage der Teile im Bestücker von JLCPCB | Nur in der Vorschau von JLCPCB nach dem Hochladen prüfbar. Hochladen gehört nicht zum Prüfauftrag. Die Werte in `drehkorrekturen.csv` sind bis auf 2 Teilenummern in SOT-23 Vermutungen |
| Darstellung in der Vorschau von JLCPCB: roter Punkt, Bauteilbild, ob die SMA-Buchse mit Körper erscheint | Vorschau nicht geöffnet. Die Hilfeseite von JLCPCB zum roten Punkt habe ich am 2026-12-24 über das Abrufwerkzeug gelesen. Es liefert eine Zusammenfassung mit Zitaten, nicht den Seitentext (F-43) |
| Beleg für SOT-23 (Padbild von C408389 und C20917 bei EasyEDA/JLCPCB) | Der Beleg liegt seit Runde 5 in `fertigung/drehkorrekturen_beleg.md`. Die Abfrage der Schnittstelle ist laut Prüfauftrag untersagt, die Angaben zu EasyEDA sind damit nicht nachgeprüft. Die Angaben zum KiCad-Footprint stimmen |
| Wortlaut der Optionen im Bestellformular von JLCPCB (Seriennummer, Via-Abdeckung, Bestätigung der Bauteillage) | Formular nicht geöffnet, Hilfeseite zur Seriennummer in Runde 3 nicht abrufbar |
| Tagesbestand der 96 Teilenummern, Preise, RoHS (R-12) | In Runde 4 und 5 nicht neu abgefragt. Der örtliche Katalogabzug ist weiter vom 2026-10-26. Den Nachweis `validation/2026-12-24-sourcing/` habe ich nur angelesen (eine Stichprobe, F-43) |
| Voller Lauf von `fertigung.py` | In Runde 5 nicht selbst ausgeführt. Der Code ist gelesen. Prüfliste, Zeichnung und Archiv des Entwurfs sind mit eigenem Code oder mit einem eigenen Lauf der Teilskripte nachgerechnet. Die neuen Abbrüche in Zeile 29 bis 32 und 39 sind gelesen, nicht ausgelöst |
| Aussehen der drei PDF in anderen Betrachtern und im Ausdruck | Geprüft mit `pdftocairo` (60 bis 1400 dpi in Runde 5). `pdftoppm` ließ in Runde 4 bei 400 dpi Teile der dünnen Umrisse weg. Acrobat, Browser und Papier nicht geprüft |
| Jede der 379 Referenzen der Zeichnung einzeln am Bild | Am Bild angesehen sind das ganze Blatt und 16 Ausschnitte. Für alle 379 Referenzen ist die Lage gerechnet (Abstand zu Linien, Texten und Kante), nicht jede einzeln gelesen |
| Vias in Paste, Schraubbohrungen, Seriennummernfeld | In Runde 4 und 5 nicht selbst neu gerechnet. Kupfer, Paste, Bohrungen, Lötstopp und die Grafik des Drucks sind objektgleich mit Runde 3. Die Nachweise im Paket tragen die Prüfsumme der Platine |
| `generator/pflicht.sh`, `check_serial_mark.py`, `check_mounting_holes.py` | Nicht Teil des Auftrags. `via_paste.py` nur gelesen |
| Quelle B der Drehkorrekturen im Wortlaut | Das Abrufwerkzeug lieferte in Runde 3 eine Zusammenfassung je Bauform, nicht die Datei |
| Datenblätter der genauen Teile aus F-29 | Fehlen im Ordner. Geprüft nur gegen die übliche Belegung |
| Maßzeichnungen der Elkos C902, C904, C906 | Nicht im Ordner. Baugröße aus der Typbezeichnung und dem Gehäuse im Katalog (D 6,3 × L 7,7 mm, D 10 × L 10,2 mm) |
| SPICE-Läufe, Feldlöser-Ergebnis 50,8 Ω und 101,8 Ω, Strom- und Wärmerechnung `pdn.txt` | Nicht neu gerechnet. Kupfer und Bauteile sind unverändert |
| ERC | In Runde 3 bis 5 nicht neu gerechnet, Schaltplan laut Prüfauftrag unverändert |
| Lötbarkeit der 38 bedrahteten Teile bei JLCPCB, Aufpreise | Offen laut `bestellhinweise.md`, Punkte 3 bis 5 |
| Erreichbarkeit der Testpunkte für den Prüfroboter | Grenzen des Roboters nicht gesetzt |
| Schaltplan-PDF und Lesbarkeit der Blätter | Geprüft wurde die Netzliste |
| Firmware (D4, S5, S11, S12, Vergleich zu S4, Pflichten 1 bis 8) | Nicht Gegenstand |
| Alles, was erst das Muster zeigt: E3, E8, D5 (T09), M5 (T12), M6 (T13), M9, Kontaktwiderstand bei µA (T11), Erwärmung der BSP149, Lesbarkeit der Referenzen mit 0,8 mm | Messung oder Sichtprüfung am Muster nötig |

Nebenwirkung der Prüfung: Beim Export der Platine aus Runde 2 hat kicad-cli in Runde 3 die Datei `.tools/layout-output/wurzel_alt2/mux-v2.kicad_prl` angelegt (2293 Bytes, Ansichtseinstellungen, Zeitstempel 03:29:14 wie mein Export). Ich habe sie nicht gelöscht. Geschrieben habe ich im Projekt sonst nur diese Datei, auch in Runde 5.
