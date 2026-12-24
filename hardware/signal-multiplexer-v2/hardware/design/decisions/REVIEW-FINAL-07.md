# REVIEW-FINAL-07: Sind F-44 und F-45 behoben, ohne neue Fehler?

Prüfer: Fable, Stufe „Extra High". Das Ergebnis steht in [fehlerliste.md](../fehlerliste.md), Runde 7. Der Prüfer schreibt nur diese eine Datei. Einstufung und Bestehensregel wie in [REVIEW-FINAL-01](REVIEW-FINAL-01.md). Umfang: kurze Nachprüfung, wie in Runde 6 (Q8) verlangt.

## Gegenstand

| Was | Datei |
|---|---|
| Platine | `mux-v2.kicad_pcb`, sha256 `46fd42847ef996472133e02f482c9f92dd22e5337530b0fee9437d4c6ffbcc93` |
| Platine aus Runde 6 zum Vergleich | sha256 `7b797cc1e9c433b2a34ae11ca5deeb06dc7574198317ce9c10a4ac33476013cc`, Kopie `C:/Users/luisk/AppData/Local/Temp/claude/s/975989952135/scratchpad/v2/mux-v2_7b79.kicad_pcb` |
| Übernahme | [validation/2026-12-24-polzeichen/](../../validation/2026-12-24-polzeichen/README.md) |
| Fertigungsdaten (Entwurf) | `production/mux-v2-revA-entwurf/` |

## Umsetzung

| Befund | Was geändert ist | Wo |
|---|---|---|
| F-44 | „+" und „−" an J802 stehen waagrecht, 1,5 mm hoch, Strich 0,2 mm, Mitte bei x = 123,5. Kupfer und Füllung sind nicht angefasst | Platine, `libs/mux.pretty/AMASS_XT60PB-F_Vertical.kicad_mod`, `generator/fpvariants.py`, `generator/umbau_polzeichen.py` |
| F-45 | Abweichung A11 zu T6 mit Grund und Folge eingetragen | `README.md` |
| F-46 | nichts, Hinweis zur Kenntnis genommen | – |
| F-47 | Wortlaut von R-09 berichtigt | `design-review-mux-v2.md`, `befunde.json` |
| F-48 | J802 steht im Ablauf der Bestellhinweise als eigener Schritt 6 | `fertigung/bestellhinweise.md` |
| F-49 | Layout unverändert. Ein Versatz der Vias um mehr als 0,2 mm trifft die Lötflächen von D1201 bis D1204. T19 prüft den Schirm jetzt auch mit seitlichem Druck auf die Buchse. Für die nächste Revision steht es in den Erkenntnissen (Nr. 55) | `Teststrategy.md`, `techtree-learnings.md` |
| F-50 | Bestückungszeichnung: kein Punkt an D1201 bis D1204, die Legende nennt ihre Lage und Reihenfolge | `generator/zeichnung.py` |
| F-51 | Neues Paket liegt in `production/`, das alte ist ersetzt | `production/mux-v2-revA-entwurf/` |
| F-52 | Langlöcher an J801 stehen in den Bestellhinweisen. Umriss des K801-Footprints und Drehung von D1201 bleiben, beides ist ohne Wirkung | `fertigung/bestellhinweise.md` |

Gemessen im Gerber-Druck: „−" an J802 ist 1,34 mm breit und 0,20 mm hoch, „+" 1,34 × 1,34 mm. Gegenüber dem Paket aus Runde 6 (`.tools/layout-output/fertigung_probe12/`) ist nur `F_Silkscreen` anders, Stückliste, Bestückungsdatei und Prüfliste sind Byte für Byte gleich, die Zeichnung ist wegen F-50 neu.

`generator/chk.sh` kennt jetzt die Option `ohne` (keine neue Füllung bei reinen Druckänderungen).

## Prüffragen

| Nr. | Frage |
|---|---|
| Q1 | Ist auf der Platine gegenüber Runde 6 nur der Aufdruck an J802 anders? |
| Q2 | Sind beide Polzeichen an J802 im Gerber-Bild richtig, lesbar und frei von Pads und Nachbartexten? |
| Q3 | Passt das Paket in `production/` zur Platine (Prüfsummen, Gerber, Bohrdaten, Stückliste, Bestückungsdatei, Prüfliste, Zeichnung)? |
| Q4 | Sind die Änderungen an den Unterlagen richtig und widerspruchsfrei? |
| Q5 | Ist das Review bestanden? |

## Ergebnis

**Runde 7 bestanden** (Fable, 24.12.2026). Nichts ist blockierend, wichtig oder klein offen. Q1 bis Q5: ja. Die Platine ist gegenüber Runde 6 nur an den zwei Polzeichen von J802 anders, das Paket in `production/` gehört zu ihr.

Zwei neue Hinweise, keiner verlangt eine Änderung an der Platine:

| ID | Inhalt | Umgang |
|---|---|---|
| F-53 | „−" an J802 steht 1,13 mm vor der Referenz „J902", „+" 1,37 mm vor „NOT-HALT" | bleibt. J902 hat keine Polung. Bei der nächsten Änderung der Platine die Referenz J902 versetzen |
| F-54 | T19 nannte das offene Kabelende nicht. Für gedrehte Minuszeichen gab es keine Prüfung. Die Begründung zu F-49 war gerundet (frei sind 0,10 bis 0,30 mm) und gilt nicht für das Via von LAN_TCT. Eine Zeile in `pflicht.sh` war nicht genannt | nach dem Review ergänzt: Wortlaut T19 und `generator/polzeichen.py` in `pflicht.sh`. Es findet das alte Minuszeichen aus Runde 6 und besteht auf der neuen Platine |
