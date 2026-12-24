# Bestellhinweise mux-v2 Rev. A

**Entwurf.** Noch nicht freigegeben. Die Freigabe (Gate 6) und die Bestellung macht Luis. Das Paket erzeugt `generator/fertigung.py` aus der angenommenen Platine. Der geprüfte Entwurf liegt unter `production/mux-v2-revA-entwurf/` (nicht im Git, jederzeit neu erzeugbar).

## Dateien aus dem Fertigungspaket

| Datei | Verwendung |
|---|---|
| `mux-v2_gerber.zip` | hochladen: 11 Lagen und 2 Bohrdateien. Bohrpläne und Job-Datei sind absichtlich nicht enthalten |
| `mux-v2_bom.csv` | hochladen: Stückliste |
| `mux-v2_cpl.csv` | hochladen: Bestückungsdatei. Lage ist die Mitte der Pads, Winkel mit den Werten aus [drehkorrekturen.csv](drehkorrekturen.csv) |
| `mux-v2_drehpruefung.csv` | nicht hochladen: Prüfliste für die Vorschau, 164 Teile mit Soll-Lage von Pin 1 |
| `mux-v2_bestueckungszeichnung.pdf` | auf Rückfrage mitschicken, sonst für Inbetriebnahme und Nacharbeit |
| `mux-v2_bestueckungsdruck_*.pdf`, `pruefsummen.csv` | nicht hochladen |

## Leiterplatte

| Option bei JLCPCB | Wert |
|---|---|
| Lagen, Maße, Dicke | 4 Lagen, 200 × 140 mm, 1,6 mm |
| Lagenaufbau | JLC04161H-7628 |
| Kupfer | außen 1 oz, innen 0,5 oz |
| Impedanzkontrolle | ja, Tabelle unten |
| Oberfläche | ENIG (bleifrei, eben für den W5500 mit 0,5 mm Raster). Von Luis bestätigt am 24.12.2026 |
| Lötstopplack, Druck | grün, weiß. Das Feld für die Seriennummer braucht weißen Druck |
| Via-Abdeckung | mit Lack abgedeckt (Tented). Die Daten haben an keinem der 3270 Vias eine Öffnung |
| Material | FR-4, Standard von JLCPCB. Eine UL-Bestätigung ist für den Eigengebrauch nicht nötig |
| Kleinste Leitung, Abstand, Via | 0,15 mm, 0,15 mm, 0,6/0,3 mm |
| Trennung | einzeln gefräst, kein V-Ritz |
| Produktionsdatei bestätigen | ja |

## Seriennummer (Pflicht, keine Ausnahme)

| Option „Mark on PCB" | Wert |
|---|---|
| Typ | 2D barcode&Number |
| Code | QR code |
| Größe | 8 × 8 mm |
| Position | Specify Position (weißes Feld oben, rechts neben C902) |
| Prefix | MUXV2A |
| Unique number | aktiviert lassen |
| Laufende Nummer | 4 Stellen, Start 0001 |

Vor der Freigabe der Produktionsdatei in Lage `qrt` prüfen, dass Code und Nummer im Feld liegen. „Remove Mark" ist verboten.

## Impedanztabelle

Quelle: `impedance_table` aus `validation/2026-12-24-polzeichen/fertigungspruefung/pair_geometry.json`.

| Gruppe | Lage | Bezug | Breite | Abstand |
|---|---|---|---|---|
| 100 Ω differentiell | L1 | L2 | 0,21 mm (8,27 mil) | 0,15 mm (5,91 mil) |
| 50 Ω einzeln | L1 | L2 | 0,33 mm (12,99 mil) | – |

Ausnahme: 3,0 mm von LAN_TX_P laufen nach einem Lagenwechsel auf L4. Das ist elektrisch ohne Wirkung und braucht keine eigene Vorgabe.

Text für die Bestellung: “Fan-outs at pads and the length tuning have a wider gap of 0.29 mm on short sections. The nominal values apply, not an average.”

Ändert JLCPCB Werte oder die Toleranz, entscheidet Luis.

## Bestückung

| Punkt | Wert |
|---|---|
| Seite | nur oben |
| Art | Standard PCBA |
| Menge | 5 Leiterplatten, davon 2 bestückt (aus dem Konzept, von Luis bestätigt am 24.12.2026) |
| Bestätigung der Bauteillage | ja, falls JLCPCB sie anbietet („Confirm Parts Placement") |
| Bauteile | 100 Teilenummern, 374 Teile, davon 38 mit bedrahteten Anschlüssen |
| Nicht bestückt | FID1–3, H1–H4, JP601, JP602, JP701, JP702, JP801, alle Testpunkte |
| Langlöcher | zwei durchkontaktierte Langlöcher 0,8 × 1,9 mm für die Laschen von J801, in `mux-v2-PTH.drl` als Fräsbefehl. In der Produktionsdatei prüfen, dass beide als Langloch und metallisiert erscheinen |
| Zukauf | Pico 2 H, steckt auf J1001 und J1002 |
| Prozessränder | an allen vier Seiten erlauben. SMA-Buchsen (oben), LAN-Buchse (rechts, 0,5 mm), XT30PW, XT60PW und Klemmen (unten, links) ragen über die Kante |

## Vor der Bestellung prüfen

| Nr. | Prüfung | Stand |
|---|---|---|
| 1 | Drehung und Lage aller 164 Teile aus `mux-v2_drehpruefung.csv` in der Vorschau, Ablauf unten | offen, **Pflicht** |
| 2 | Bestand aller 100 Teilenummern am Bestelltag, zuerst K801 (C87365, 804 Stück, keine Zweitquelle) | offen. Letzter Stand: Katalog von JLCPCB vom 26.10.2026, 18 Positionen zusätzlich live bei LCSC am 23. und 24.12.2026 |
| 3 | JLCPCB lötet alle 38 bedrahteten Teile | offen |
| 4 | Aufpreis und Toleranz der Impedanzkontrolle | offen |
| 5 | Gebühren für Extended-Teile (56 Teilenummern) | offen |

### Ablauf für Punkt 1

JLCPCB zählt die Drehung je Bauform anders als KiCad. Die Korrekturen in [drehkorrekturen.csv](drehkorrekturen.csv) sind nur für zwei Teilenummern belegt (C408389 und C20917, 8 Teile, [Beleg](drehkorrekturen_beleg.md)). Bei 67 Teilen stammen sie aus Tabellen von Anwendern und sind nur vermutet. Für 89 Teile gibt es keine Angabe.

1. Stückliste und Bestückungsdatei hochladen, Vorschau öffnen. Noch nicht bestellen.
2. Je Zeile der Prüfliste vergleichen: Liegt Pin 1 dort, wo die Spalte „Pin 1 liegt" es nennt (Ansicht von oben)? Bei Dioden und LEDs ist Pin 1 die Kathode, bei Elkos der Pluspol. Achtung bei den 7 LEDs (C2286): Das Datenblatt zählt umgekehrt, dort ist Pin 1 Plus. Maßgeblich ist die grüne Markierung am Bauteil, sie zeigt die Kathode. Bei D1201 bis D1204 ist die Drehung um 180° ohne Wirkung, sie haben keine Polung. K801 hat keinen Pin 1, die Liste nennt dort die Lage von Pin A1. Beispiel: C902 hat Pin 1 links, dort ist Plus. Steht dort „in der Mitte", zählt die Spalte „Merkmal Koerper": Bei den 9 SMA-Buchsen muss die Buchse nach oben über die Platinenkante zeigen. Der rote Punkt in der Vorschau ist nicht sicher Pin 1. Im Zweifel mit dem Zeichen im Bestückungsdruck (`mux-v2_bestueckungsdruck_oben.pdf`) und der Bestückungszeichnung vergleichen.
3. Zuerst die 101 Teile prüfen, bei denen die Spalte „passt auch gedreht um" gefüllt ist. Sie passen auch verdreht auf die Pads, die Vorschau sieht dann trotzdem richtig aus. Darunter sind die Elkos, die Dioden und LEDs mit zwei Anschlüssen, die ICs mit zwei Pinreihen, U1201, die Wandler U602 und U702, die SMA-Buchsen, die Klemmen und die meisten Stecker. Maßgeblich ist die Spalte.
4. Weicht eine Bauform ab: Winkel in `drehkorrekturen.csv` ändern, Teilenummer in der Spalte `belegt_fuer` ergänzen, Paket neu erzeugen und erneut hochladen. Nicht nur in der Vorschau drehen, sonst fehlt die Korrektur beim nächsten Mal.
5. Die 38 bedrahteten Teile und Q601, Q701 auch auf die Lage prüfen. Dort weicht der Ursprung des Footprints um 1,9 bis 24,1 mm von der Mitte ab.
6. **J802 (Ausgang LAST) einzeln prüfen:** Die Buchse passt auch um 180° gedreht in die Bohrungen, dann ist der Ausgang verpolt. Die abgeschrägte Seite gehört nach unten zum Platinenrand, dort liegt „−". Nach der Lieferung die Polung von J801 und J802 mit dem Durchgangsprüfer messen, bevor Spannung anliegt (`bringup_procedure.md`, Schritt 2).
