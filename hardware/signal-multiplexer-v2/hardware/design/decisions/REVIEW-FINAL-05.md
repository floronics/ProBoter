# REVIEW-FINAL-05: Ist F-41 geschlossen?

Prüfer: Fable, Stufe „Extra High". Das Ergebnis steht in [fehlerliste.md](../fehlerliste.md), Runde 5. Der Prüfer schreibt nur diese eine Datei. Einstufung und Bestehensregel wie in [REVIEW-FINAL-01](REVIEW-FINAL-01.md).

## Gegenstand

| Was | Datei |
|---|---|
| Platine | `mux-v2.kicad_pcb`, sha256 `a647fafbca490d41fd8f8d7eed70837c854b78a813022a2d240c3dc0a2f5edf3`, unverändert seit Runde 4 |
| Fertigungsdaten (Entwurf) | `.tools/layout-output/fertigung_probe9/`. Gerber, Bohrdaten, Stückliste und Bestückungsdatei inhaltlich gleich mit `fertigung_probe6/` |

## Antwort auf die Befunde aus Runde 4

| ID | Umsetzung |
|---|---|
| F-41 | Prüfliste mit zwei neuen Spalten. „Merkmal Koerper" nennt die Seite, zu der der Körper ragt (SMA: „Koerper ragt nach oben"). Liegt Pin 1 in der Mitte, steht das so im Feld. Ein Teil ohne jedes Merkmal bricht das Skript ab. Schritt 2 der Bestellhinweise nennt die SMA-Buchsen |
| F-37 | Legende mit Titel, Revision, Erklärung von Punkt und Stern und ein Balken von 50 mm auf allen drei Blättern. Angabe 2:1 berichtigt |
| F-38 | Text weicht dem eigenen Umriss, inneren Linien und der Platinenkante aus. Teile ohne Umriss weichen fremden Linien aus. Nicht bestückte Teile tragen einen Stern |
| F-39 | `drehkorrekturen.csv` führt die belegten Teilenummern einzeln (8 Teile belegt, 67 vermutet), Beleg in [drehkorrekturen_beleg.md](../../fertigung/drehkorrekturen_beleg.md). Welche Teile auch verdreht passen, rechnet das Skript aus dem Padbild: 97 Teile, Spalte „passt auch gedreht um" |
| F-40 | Abbruch bei fehlender oder abgeschnittener Datei im Archiv, bei bestückbaren Teilen ohne LCSC-Nummer, bei unbekannten Gerber-Befehlen und bei Druck näher als 0,10 mm an einer Öffnung |

## Prüffragen

| Nr. | Frage |
|---|---|
| Q1 | Ist F-41 geschlossen? Stimmen „Merkmal Koerper" und „passt auch gedreht um" für alle 160 Teile? |
| Q2 | Sind Gerber, Bohrdaten, Stückliste und Bestückungsdatei gegenüber Runde 4 unverändert? |
| Q3 | Haben die Änderungen an Zeichnung und Skripten neue Fehler erzeugt? |
| Q4 | Ist das Review bestanden? |

## Ergebnis

**Bestanden (24.12.2026).** Kein Befund „blockierend", „wichtig" oder „klein" ist offen. F-41 ist geschlossen, F-37 bis F-40 sind umgesetzt.

Neu sind zwei Hinweise ohne nötige Änderung: F-42 (Darstellung von SW1001 und D903 in der Bestückungszeichnung, bleibt so) und F-43 (Bestellhinweise, ergänzt).

Nicht belegt ist die Drehlage der Teile bei JLCPCB. Sie lässt sich nur in der Vorschau prüfen und ist Pflicht vor der Bestellung.
