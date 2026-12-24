# Verbindlicher Techtree-Plan mux-v2

Stand 24.12.2026. Einziger gültiger Plan: Auftrag, Rechte, Phasenstand, Entscheidungen, nächster Schritt. Der Stand wird ersetzt, nicht fortgeschrieben. Anforderungen und Risiken stehen im [README](../README.md), Gruppen in [design-blocks.json](../design-blocks.json), Nachweise unter `validation/`.

## 1. Auftrag und Ausgangslage

- **Auftrag (Luis):** die Multiplexer-Platine mit dem KiCad-Techtree komplett entwerfen, danach Review durch Fable in „Extra High" mit einem Fehlerdokument, dann nacharbeiten, bis keine Fehler mehr offen sind.
- **Arbeitsstand:** eingecheckt und gepusht auf dem Branch `claude/mux-v2`, nicht in `master` übernommen. Im Arbeitsverzeichnis von `master` liegen dieselben Dateien ohne Commit. Jeder weitere Commit und jeder Push braucht die Freigabe durch Luis.
- **Werkzeuge:** KiCad 10.0 (`.kicad-techtree.json`), Techtree-Commit `8bd25e9`, KRT-Commit `73b922f`.
- **Lagenaufbau:** JLC04161H-7628, 1,6 mm. L1 Bauteile und 50 Ω, L2 GND mit PGND-Insel, L3 VCOIL und +5V, L4 Signale, GND und Testpunkte (REVIEW-ARCH-01 F3).
- **Feste Teile:** Anker in `generator/place.py` (`FIX`), Umriss 200 × 140 mm, Radius 3 mm. Der Umriss ist von Luis freigegeben (24.12.2026).
- **Impedanz:** 50 Ω auf L1 mit 0,33 mm. 100 Ω differenziell auf L1 mit 0,21/0,15 mm ([Rechnung](../validation/2026-12-23-impedanz/README.md)). Keine Längenanpassung, die Paare sind unter 15 mm lang.
- **Messseite:** B.Cu. Kleinste Testfläche 1,5 mm.
- **Seriennummer:** Feld 8 × 8 mm auf F.SilkS, Mitte bei (190, 116) mm.
- **Schraubbohrungen:** 4 × M3, Pad auf GND, Kopfdurchmesser 5,5 mm.
- **Produktqualifikation:** Platine für den Eigengebrauch, siehe [produktakte/einordnung.md](../produktakte/einordnung.md). Von Luis bestätigt am 24.12.2026: nur eigenes Labor, EMV-Klasse A, bis 40 °C.

## 2. Rechte

| Datum | Recht | Bestätigt durch | Wirkung und Grenzen |
|---|---|---|---|
| 23.12.2026 | „hier in dem Projekt mit KeyCard das Multiplexer-Board komplett von Anfang bis Ende zu designen" | Luis | Entwurf aller Phasen im Projektordner |
| 23.12.2026 | Platzieren, Routen und Annehmen von Kandidaten in den Arbeitsdateien | Fable (Regel vom 24.10.2026) | Kein Commit oder Push, kein Umriss, keine Netzliste oder Stückliste ohne Review, keine Fertigung |
| 24.12.2026 | Umriss 200 × 140 mm: „Umriss passt" | Luis | Weicht von L6 (SOLL 160 × 100 mm) ab, siehe A5 im README. Keine Freigabe für Commit, Fertigung oder Bestellung |
| 24.12.2026 | „Committe die Änderungen im Arbeitsverzeichnis" | Luis | Ein lokaler Commit auf `claude/mux-v2`, kein Push |
| 24.12.2026 | 120 Ω im Durchgangstest: „120 Ω passt" | Luis | Annahme der Abweichung A8 (D1, D2), schließt die offene Frage aus F-28 |
| 24.12.2026 | Sicherung LAST 12 A träge: „12 A passt" | Luis | Teil von A6, gilt weiter. R-05 ist jetzt durch das Relais mit 20 A behoben |
| 24.12.2026 | Einsatz nur im eigenen Labor, EMV-Klasse A, bis 40 °C: „Stimmt" | Luis | Eine Abgabe an andere öffnet die Einordnung neu. Die EMV-Pflichten bei Eigengebrauch sind nicht abschließend geklärt |
| 24.12.2026 | Neun Datenblätter von jlcpcb.com herunterladen (F-29): „Ja, herunterladen". Alle Datenblätter dauerhaft in Google Drive unter Hardware ablegen und im Projekt darauf verweisen | Luis | Erledigt. Der Abgleich ergab keine Abweichung. F-29 ist seit Runde 6 geschlossen |
| 24.12.2026 | Datenblätter der übrigen 52 Bauteiltypen von jlcpcb.com herunterladen: „Ja, alle laden" | Luis | Erledigt, 18 Dateien. Die Platine bleibt unverändert. Für zwei Typen ist das verlinkte Datenblatt das falsche |
| 24.12.2026 | Datenblatt der 2-kV-Kondensatoren C905 und C1215 von lcsc.com herunterladen: „Ja, herunterladen" | Luis | Ohne Erfolg. LCSC liefert dieselbe Datei bis 50 V wie JLCPCB, auch für verwandte 2-kV-Typen |
| 24.12.2026 | R-05 bis R-11 im Entwurf verbessern statt annehmen: „versuch mal lieber die ich jetzt gerade angenommen habe, nochmal zu verbessern. Die 7" | Luis | Ersetzt die Annahme von R-06 bis R-11 vom selben Tag. Änderung von Schaltplan, Stückliste und Layout für diese sieben Befunde |
| 24.12.2026 | LAST mit XT60 statt XT30: „Ja, XT60 für LAST" | Luis | Abweichung A10 von L9. PSU-A und PSU-B bleiben XT30 |
| 24.12.2026 | Sieben Datenblätter für den Umbau von jlcpcb.com herunterladen: „Ja, herunterladen" | Luis | Erledigt, vier davon gehören zu verbauten Teilen und liegen im Projekt und in Drive |
| 24.12.2026 | ENIG, 5 Leiterplatten, davon 2 bestückt: „Passt so" | Luis | Nur die Optionen. Freigabe zur Fertigung (Gate 6) und Bestellung bleiben offen |
| 24.12.2026 | „Leg das mal alles ab, commit und pushe den aktuellen Stand“ | Luis | Ein Commit mit dem Umbau R-05 bis R-11 und allen Unterlagen, Push des Branches `claude/mux-v2`. Kein Merge nach `master`. Bestellt wird später, Gate 6 bleibt bis dahin offen |
| 23.12.2026 | Projekteigener Router für Stufe 2a und 2b | Fable (REVIEW-PLACE-01 F5) | 50 Ω, LAN, Quarz und Kelvin bleiben geskriptet. Annahme nur nach Geometrieprüfung, DRC und KRT |

## 3. Phasen und Stufen

| Phase/Stufe | Kriterium | Stand | Nachweis |
|---|---|---|---|
| 1 Schaltplan | Gate 1 | bestanden, Auflagen umgesetzt | REVIEW-SCH-01, ERC 0 Fehler, 4 erklärte Warnungen |
| 1.5 Teststrategie | Messpunkt für jede Messung | bestanden, 43 Punkte auf B.Cu | [Teststrategy.md](../Teststrategy.md) |
| 2 Beschaffung | Bestand, Zweitquelle, RoHS | Bestand geprüft, 100 Teilenummern. RoHS: 68 von 100 Bauteiltypen konform laut DigiKey oder Mouser, 18 laut Datenblatt des Herstellers, 14 unbekannt (R-12). Datenblätter: 98 von 100, für die 2-kV-Kondensatoren C905 und C1215 führen JLCPCB und LCSC keines, [Abgleich](../validation/2026-12-24-datenblaetter/README.md) | `validation/2026-12-24-sourcing/`, `validation/2026-12-24-sourcing-r05-r11/`, [bauteile.md](../produktakte/material/bauteile.md) |
| 3 Platzierung | Gate 3 | bestanden | `validation/2026-12-23-gate3/` |
| Seriennummer | `check_serial_mark.py` | bestanden | `validation/2026-12-24-polzeichen/fertigungspruefung/` |
| Schraubbohrungen | `check_mounting_holes.py` | bestanden | `validation/2026-12-24-polzeichen/fertigungspruefung/` |
| 4.1 Hochgeschwindigkeit | alle Netze verbunden | angenommen, LAN-Buchse mit ESD-Dioden neu geführt | `validation/2026-12-23-routing-r9/`, `validation/2026-12-24-r05-r11/` |
| 4.2 Signale | alle Netze verbunden | angenommen | wie 4.1 |
| 4.3 Leistung | verbunden, Stromnachweis | angenommen, höchstens 7,0 K, Lastpfad 6,1 K bei 8 A | `validation/2026-12-24-rxc-abstand/pdn.txt` |
| 4.4 Testpunkte | `check_probe_access.py` | bestanden | `validation/2026-12-24-polzeichen/fertigungspruefung/` |
| 4.5 GND und Flächen | alles gefüllt und verbunden | angenommen, L3 gefüllt | `validation/2026-12-23-l3-fuellung/`, `validation/2026-12-24-review1-korrektur/`, `validation/2026-12-24-via-c902/`, `validation/2026-12-24-druck-head-tp/`, `validation/2026-12-24-druck-3v3a/`, `validation/2026-12-24-r05-r11/`, `validation/2026-12-24-rxc-abstand/`, `validation/2026-12-24-polzeichen/` |
| 5 Review | keine offenen Fehler | **bestanden** in Runde 7 (Platine `46fd4284…`), mit dem Umbau R-05 bis R-11. Offen ist nur R-12 (RoHS-Angaben, niedrig) | [Design-Review](../produktakte/04_risiko_design/design-review-mux-v2.md), [Prüfauftrag Runde 7](decisions/REVIEW-FINAL-07.md), [Fehlerliste](fehlerliste.md) |
| 6 Fertigungsdaten | Freigabe durch Luis | Entwurf erzeugt, Gate 6 offen | `production/mux-v2-revA-entwurf/` (nicht im Git), `generator/fertigung.py`, [Bestellhinweise](../fertigung/bestellhinweise.md) |

## 4. Entscheidungen

| ID | Stand | Inhalt |
|---|---|---|
| REVIEW-ARCH-01 | entschieden (Fable) | Architektur, Massen, Lagen, siehe [Paket](decisions/REVIEW-ARCH-01.md) |
| REVIEW-SCH-01 | entschieden (Fable) | Gate 1 mit 12 Befunden, siehe [Paket](decisions/REVIEW-SCH-01.md) |
| REVIEW-SCH-02 | entschieden (Fable) | Lösungen und Bauteile für R-05 bis R-11, siehe [Paket](decisions/REVIEW-SCH-02.md) |
| REVIEW-PLACE-01 | entschieden (Fable) | Grobanordnung V1, zwei blockierende Befunde behoben, siehe [Paket](decisions/REVIEW-PLACE-01.md) |
| REVIEW-FINAL-01 | entschieden (Fable) | Runde 1 nicht bestanden: 1 blockierend, 3 wichtig, 11 klein, 9 Hinweise |
| REVIEW-FINAL-02 | entschieden (Fable) | Runde 2 nicht bestanden: nichts blockierend oder wichtig, 3 klein (F-25 bis F-27), 2 Hinweise. Q1 (LAN_RX_P) und Q2 (Referenzen 0,8 mm) angenommen |
| REVIEW-FINAL-03 | entschieden (Fable) | Runde 3 nicht bestanden: nichts blockierend oder wichtig, 4 klein (F-30 bis F-33), 3 Hinweise |
| REVIEW-FINAL-04 | entschieden (Fable) | Runde 4 nicht bestanden: Platine ohne offenen Befund, 1 klein (F-41, Prüfliste), 4 Hinweise |
| REVIEW-FINAL-05 | entschieden (Fable) | **Runde 5 bestanden**, 2 neue Hinweise (F-42, F-43), siehe [Paket](decisions/REVIEW-FINAL-05.md) |
| REVIEW-FINAL-06 | entschieden (Fable) | Runde 6 nicht bestanden: R-05 bis R-11 behoben, 2 klein (F-44, F-45), 7 Hinweise, siehe [Paket](decisions/REVIEW-FINAL-06.md) |
| REVIEW-FINAL-07 | entschieden (Fable) | **Runde 7 bestanden**, F-44 und F-45 behoben, 2 neue Hinweise (F-53, F-54), siehe [Paket](decisions/REVIEW-FINAL-07.md) |

**Offen für Luis:** Gate 6 (Freigabe zur Fertigung) und die Bestellung zu einem späteren Zeitpunkt. Der Halter muss auf 200 × 140 mm passen, die Kabel für LAST brauchen XT60.

## 5. Stand und nächster Schritt

- Platine: `mux-v2.kicad_pcb`, sha256 `46fd4284…`, geroutet und angenommen. 429 Footprints, davon 374 bestückt. DRC mit Abgleich zum Schaltplan: 0 Fehler, 0 offene Verbindungen, 0 Abweichungen.
- Bekannte Prüfhinweise ohne harten Fehler: kurze Pad-Anschlüsse, 90-Grad-Ecken an langsamen Leitungen, 3 kurze Umwege.
- **Nächster Schritt:** Freigabe durch Luis (Gate 6). Der Fertigungsentwurf in `production/` gehört zu dieser Platine und ist in Runde 7 mitgeprüft. Vor der Bestellung die Drehprüfung in der Vorschau von JLCPCB nach den [Bestellhinweisen](../fertigung/bestellhinweise.md).

## 6. Einstieg

```powershell
git status -sb
```

Schaltplan erzeugen und prüfen:

```powershell
python -X utf8 generator/build.py
```

Fertigungsprüfungen auf der Platine im Projektordner:

```powershell
python -X utf8 generator/manifest.py validation/2026-12-24-rxc-abstand/fertigungspruefung
```

Änderungen an der gerouteten Platine laufen als Kandidat: `generator/sync.py` (Netzliste), `hand.py` (Leitungen), `silk_neu.py` (Druck), dann `chk.sh` (auf einer Platine mit Flächen: `fuellen:<Namen>`), bei reinen Druckänderungen `ohne` (geprüftes Kupfer behalten), nach einem Speichern aus KiCad mit neuer Füllung `fuellung_halten.py`, **`pflicht.sh` (alle Pflichtprüfungen)**, `kandidat.py` (Paket mit Plan), `verify_schnell.py` und `accept_candidate.py`.
