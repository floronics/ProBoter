# Verbindlicher Techtree-Plan mux-v2

Stand 24.12.2026. Einziger gültiger Plan: Auftrag, Rechte, Phasenstand, Entscheidungen, nächster Schritt. Der Stand wird ersetzt, nicht fortgeschrieben. Anforderungen und Risiken stehen im [README](../README.md), Gruppen in [design-blocks.json](../design-blocks.json), Nachweise unter `validation/`.

## 1. Auftrag und Ausgangslage

- **Auftrag (Luis):** die Multiplexer-Platine mit dem KiCad-Techtree komplett entwerfen, danach Review durch Fable in „Extra High" mit einem Fehlerdokument, dann nacharbeiten, bis keine Fehler mehr offen sind.
- **Arbeitsstand:** lokal eingecheckt auf dem Branch `claude/mux-v2`, nicht gepusht. Im Arbeitsverzeichnis von `master` liegen dieselben Dateien ohne Commit. Jeder weitere Commit und jeder Push braucht die Freigabe durch Luis.
- **Werkzeuge:** KiCad 10.0 (`.kicad-techtree.json`), Techtree-Commit `e8523bb`, KRT-Commit `73b922f`.
- **Lagenaufbau:** JLC04161H-7628, 1,6 mm. L1 Bauteile und 50 Ω, L2 GND mit PGND-Insel, L3 VCOIL und +5V, L4 Signale, GND und Testpunkte (REVIEW-ARCH-01 F3).
- **Feste Teile:** Anker in `generator/place.py` (`FIX`), Umriss 200 × 140 mm, Radius 3 mm. Der Umriss ist von Luis freigegeben (24.12.2026).
- **Impedanz:** 50 Ω auf L1 mit 0,33 mm. 100 Ω differenziell auf L1 mit 0,21/0,15 mm ([Rechnung](../validation/2026-12-23-impedanz/README.md)). Keine Längenanpassung, die Paare sind unter 15 mm lang.
- **Messseite:** B.Cu. Kleinste Testfläche 1,5 mm.
- **Seriennummer:** Feld 8 × 8 mm auf F.SilkS, Mitte bei (190, 116) mm.
- **Schraubbohrungen:** 4 × M3, Pad auf GND, Kopfdurchmesser 5,5 mm.
- **Produktqualifikation:** Platine für den Eigengebrauch, siehe [produktakte/einordnung.md](../produktakte/einordnung.md). Die Annahme braucht die Bestätigung durch Luis.

## 2. Rechte

| Datum | Recht | Bestätigt durch | Wirkung und Grenzen |
|---|---|---|---|
| 23.12.2026 | „hier in dem Projekt mit KeyCard das Multiplexer-Board komplett von Anfang bis Ende zu designen" | Luis | Entwurf aller Phasen im Projektordner |
| 23.12.2026 | Platzieren, Routen und Annehmen von Kandidaten in den Arbeitsdateien | Fable (Regel vom 24.10.2026) | Kein Commit oder Push, kein Umriss, keine Netzliste oder Stückliste ohne Review, keine Fertigung |
| 24.12.2026 | Umriss 200 × 140 mm: „Umriss passt" | Luis | Weicht von L6 (SOLL 160 × 100 mm) ab, siehe A5 im README. Keine Freigabe für Commit, Fertigung oder Bestellung |
| 24.12.2026 | „Committe die Änderungen im Arbeitsverzeichnis" | Luis | Ein lokaler Commit auf `claude/mux-v2`, kein Push |
| 23.12.2026 | Projekteigener Router für Stufe 2a und 2b | Fable (REVIEW-PLACE-01 F5) | 50 Ω, LAN, Quarz und Kelvin bleiben geskriptet. Annahme nur nach Geometrieprüfung, DRC und KRT |

## 3. Phasen und Stufen

| Phase/Stufe | Kriterium | Stand | Nachweis |
|---|---|---|---|
| 1 Schaltplan | Gate 1 | bestanden, Auflagen umgesetzt | REVIEW-SCH-01, ERC 0 Fehler, 4 erklärte Warnungen |
| 1.5 Teststrategie | Messpunkt für jede Messung | bestanden, 43 Punkte auf B.Cu | [Teststrategy.md](../Teststrategy.md) |
| 2 Beschaffung | Bestand, Zweitquelle, RoHS | Bestand geprüft, zwei neue Teile. RoHS: 43 von 96 Teilenummern belegt, 53 unbekannt (R-12) | `validation/2026-12-24-sourcing/`, [bauteile.md](../produktakte/material/bauteile.md) |
| 3 Platzierung | Gate 3 | bestanden | `validation/2026-12-23-gate3/` |
| Seriennummer | `check_serial_mark.py` | bestanden | `validation/2026-12-24-review4/serial_mark.json` |
| Schraubbohrungen | `check_mounting_holes.py` | bestanden | `validation/2026-12-24-review4/` |
| 4.1 Hochgeschwindigkeit | alle Netze verbunden | angenommen | `validation/2026-12-23-routing-r9/` |
| 4.2 Signale | alle Netze verbunden | angenommen | wie 4.1 |
| 4.3 Leistung | verbunden, Stromnachweis | angenommen, höchstens 7,7 K bei 8 A | `validation/2026-12-24-review2/pdn.txt` |
| 4.4 Testpunkte | `check_probe_access.py` | bestanden | `validation/2026-12-24-review4/` |
| 4.5 GND und Flächen | alles gefüllt und verbunden | angenommen, L3 gefüllt | `validation/2026-12-23-l3-fuellung/`, `validation/2026-12-24-review1-korrektur/`, `validation/2026-12-24-via-c902/`, `validation/2026-12-24-druck-head-tp/`, `validation/2026-12-24-druck-3v3a/` |
| 5 Review | keine offenen Fehler | bestanden. Fable-Review nach 5 Runden: kein Befund „blockierend", „wichtig" oder „klein" offen | [Design-Review](../produktakte/04_risiko_design/design-review-mux-v2.md), [Prüfauftrag Runde 5](decisions/REVIEW-FINAL-05.md), [Fehlerliste](fehlerliste.md) |
| 6 Fertigungsdaten | Freigabe durch Luis | Entwurf erzeugt, Gate 6 offen | `production/mux-v2-revA-entwurf/` (nicht im Git), `generator/fertigung.py`, [Bestellhinweise](../fertigung/bestellhinweise.md) |

## 4. Entscheidungen

| ID | Stand | Inhalt |
|---|---|---|
| REVIEW-ARCH-01 | entschieden (Fable) | Architektur, Massen, Lagen, siehe [Paket](decisions/REVIEW-ARCH-01.md) |
| REVIEW-SCH-01 | entschieden (Fable) | Gate 1 mit 12 Befunden, siehe [Paket](decisions/REVIEW-SCH-01.md) |
| REVIEW-PLACE-01 | entschieden (Fable) | Grobanordnung V1, zwei blockierende Befunde behoben, siehe [Paket](decisions/REVIEW-PLACE-01.md) |
| REVIEW-FINAL-01 | entschieden (Fable) | Runde 1 nicht bestanden: 1 blockierend, 3 wichtig, 11 klein, 9 Hinweise |
| REVIEW-FINAL-02 | entschieden (Fable) | Runde 2 nicht bestanden: nichts blockierend oder wichtig, 3 klein (F-25 bis F-27), 2 Hinweise. Q1 (LAN_RX_P) und Q2 (Referenzen 0,8 mm) angenommen |
| REVIEW-FINAL-03 | entschieden (Fable) | Runde 3 nicht bestanden: nichts blockierend oder wichtig, 4 klein (F-30 bis F-33), 3 Hinweise |
| REVIEW-FINAL-04 | entschieden (Fable) | Runde 4 nicht bestanden: Platine ohne offenen Befund, 1 klein (F-41, Prüfliste), 4 Hinweise |
| REVIEW-FINAL-05 | entschieden (Fable) | **Runde 5 bestanden**, 2 neue Hinweise (F-42, F-43), siehe [Paket](decisions/REVIEW-FINAL-05.md) |

**Offen für Luis:** Sicherung LAST 12 A träge statt 8 A, Bestätigung „nur Eigengebrauch", EMV-Klasse A und 40 °C als Annahme, 120 Ω statt 100 Ω im Durchgangstest (A8), Oberfläche ENIG und Menge 5/2, Herunterladen der 9 fehlenden Datenblätter (F-29).

## 5. Stand und nächster Schritt

- Platine: `mux-v2.kicad_pcb`, sha256 `a647fafb…` (Kupfer identisch zu `6ae44d82…`), geroutet und angenommen. DRC mit Abgleich zum Schaltplan: 0 Fehler, 0 offene Verbindungen, 0 Abweichungen.
- Bekannte Prüfhinweise ohne harten Fehler: kurze Pad-Anschlüsse, 90-Grad-Ecken an langsamen Leitungen, 3 kurze Umwege.
- **Nächster Schritt:** Entscheidungen und Freigabe durch Luis (Gate 6). Vor der Bestellung die Drehprüfung in der Vorschau von JLCPCB nach den [Bestellhinweisen](../fertigung/bestellhinweise.md).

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
python -X utf8 generator/manifest.py validation/2026-12-24-review4
```

Änderungen an der gerouteten Platine laufen als Kandidat: `generator/sync.py` (Netzliste), `hand.py` (Leitungen), `silk_neu.py` (Druck), dann `chk.sh`, bei reinen Druckänderungen `fuellung_halten.py` (geprüftes Kupfer behalten), **`pflicht.sh` (alle Pflichtprüfungen)**, `kandidat.py` (Paket mit Plan), `verify_schnell.py` und `accept_candidate.py`.
