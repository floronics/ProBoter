# Offene Fragen

Sammelstelle für Fragen an SCHUTZWERK und andere Ansprechpartner.
Beantwortete Fragen mit Antwort und Datum unten unter **Erledigt** ablegen.

Status: `offen` · `gefragt` (wartet auf Antwort) · `erledigt`

## SCHUTZWERK

| # | Frage | Kontext | Status | Datum |
|---|-------|---------|--------|-------|
|   |       |         |        |       |

## Sonstige

| # | Frage | Ansprechpartner | Status | Datum |
|---|-------|-----------------|--------|-------|
| O1 | Fertigt der Shop Bohrungen von Ø2,5 bis Ø4,5 mm in Aluminium mit 5 mm Dicke? Es sind 104 Bohrungen je Motorplatte und 24 je Seitenplatte. | laserteile4you.de | offen | 2026-12-23 |
| O2 | Ist der 230-V-Teil des Verdrahtungsplans korrekt? | Elektrofachkraft (vorhanden) | offen | 2026-12-23 |
| O3 | Hat die Crimpzange 19053 ein Sechskant mit 2,67 mm für den Schirm? Der BNC-Stecker Telegärtner J01000B0018 braucht dieses Maß für RG-178. | WiMo, vor der Bestellung klären | offen | 2026-12-23 |
| O4 | Bestätigt der Fertiger den Preis für die 12 Messing-Zylinder nach der Prüfung der Zeichnung (Toleranz ±0,05 mm, Gewinde M3 3,5 mm tief)? | JLCCNC | offen | 2026-12-24 |
| O5 | Hat die Mutter des Netzschalters höchstens 24 mm Außendurchmesser? Erst danach die Kontaktscheibe bestellen. | Selbst messen nach der Lieferung | offen | 2026-12-24 |
| O6 | Was kosten die 10 Laserplatten und die Kontaktscheibe, und lasert der Shop Löcher ab 2,5 mm in 5 mm Aluminium? Der Online-Rechner bricht am 24.12.2026 ab. | laserteile4you.de, ab 04.01.2027 | offen | 2026-12-24 |

## Erledigt

| # | Frage | Antwort | Datum |
|---|-------|---------|-------|
| S1 | Aus welchem Material ist die Schubladenplatte gefertigt? | Siebdruckplatte, 12 mm Stärke (Material grundsätzlich austauschbar). Rückwand mit den Boards: 5 mm MDF, kann auch aus Kunststoff gefertigt werden. | 2026-10-28 |
| S2 | Wie wurde der PCB Holder gefertigt? | Zwei Rechteckführungen mit gedruckten Kunststoffhaltern, die vorne einen 90°-Innenwinkel haben. Material/Fertigungsverfahren der Halter sind beliebig wählbar. | 2026-10-28 |
| S3 | Endenbearbeitung/Nut der Trapezspindel TR10x2 | Entfällt – Spindel-Variante wurde laut SCHUTZWERK nicht weiterverfolgt (siehe S4), die betroffene BOM-Position entfällt komplett. | 2026-10-28 |
| S4 | Sind die Spindel-Angaben für X/Y in der BOM veraltet? | Ja, können raus. Das war der erste Prototyp-Aufbau mit Trapezspindeln, wurde dann gegen Zahnriemen getauscht. | 2026-10-28 |
| S5 | Welche Prüfspitzen und Aufnahmehülsen setzt ihr ein? | SCHUTZWERK hat keine Bestellbezeichnung mehr (nur vermuteter AliExpress-Artikel). Eigene Auswahl getroffen, P75-kompatibel, RS Components: Prüfspitzen 261-5171 (konkav, Power/GND), 261-5193 (Nadel, Oszi/Multimeter), 261-5187 (Kegel, Vergleich), Crimp-Buchse 261-5250 für alle. Korrektur vom 2026-12-23: Der Pin im CAD (`z_pogo_pin`) ist 16,55 mm lang, nicht 31,8 mm. Die gewählten Pins passen. Der Probe-Holder bleibt wie im Original. Ein gedruckter Einsatz (`probe_tip_sleeve_insert`, ABWEICHUNG) hält die Crimp-Buchse. | 2026-10-28 |
| S6 | Gibt es Fertigungsdaten für das Probe-PCB, und welches Kabel verbindet MMCX und SMA? | Keine Gerber-/Schaltplandaten vorhanden – es ist keine funktionale Leiterplatte, sondern nur eine kleine Platine mit Aufnahmehülse (https://de.aliexpress.com/item/1005002266917025.html), die vorn ins Plastikteil eingeklebt ist und hinten per MMCX weitergeht. Das Kabel ist vermutlich RG316-Koaxkabel. | 2026-10-28 |
| S7 | Wo habt ihr die Stahlplatten lasern lassen? | Siebdruckplatte: expresszuschnitt.de. Stahlteile: laserteile4you.de. | 2026-10-28 |
| S8 | Welches Material wurde für die gedruckten Teile verwendet? | Teile mit mechanischer Belastung: PETG. ABS wurde nicht verwendet. Die Kalibrierplatte (und evtl. einzelne Halter) sind in PLA gedruckt. | 2026-10-28 |
| W1 | Können die Motorplatten in der Werkstatt gefertigt werden? | Nicht mehr nötig: Motorplatten X/X2 und Seitenplatten werden extern bei laserteile4you.de gelasert (Stahl oder Alu, 5 mm). Seit dem 2026-12-24 kommen auch Schubladenplatte und Rückwand von einem Shop (DOLD), siehe W10. | 2026-10-28 |
| W2 | Welche Schrauben und Muttern der Liste sind in der Werkstatt vorrätig? | Keine. Alle 9 Sorten kommen von DOLD. Artikelnummern und Links stehen in `bom/Bauteilliste.xlsx`. | 2026-12-23 |
| W5 | Gibt es eine Crimpzange für BNC-Stecker an Koaxkabel RG-178? | Nein. Die Crimpzange WiMo 19053 steht in `bom/Bauteilliste.xlsx`. Die Backenmaße sind noch offen, siehe O3. | 2026-12-23 |
| W8 | Gibt es eine Crimpzange für JST XH? | Nein. Die Crimpzange SN-01BM steht in `bom/Bauteilliste.xlsx`. | 2026-12-23 |
| W9 | Kann die Werkstatt die Abdeckungen aus Acrylglas bohren und aussägen? | Nicht mehr nötig: DOLD bohrt und fräst die Platten. Nötig sind 8 Löcher Ø6 mm und 4 ausgesägte Aussparungen 4 × 19 mm (ABWEICHUNG). Zeichnung: `CAD_DOLD_Bearbeitung_2026-12-24_ABWEICHUNG.pdf`, Blatt 3 und 4. | 2026-12-23 |
| W10 | Welche Teile fertigt die Werkstatt? | Keine. Shops fertigen alle Teile. DOLD: Gewinde in den Profilen, Schubladenplatte, Rückwand und Acrylglas. laserteile4you.de: 10 Laserplatten und die Kontaktscheibe. Die 4 Stäbe an den Y-Endschaltern ersetzen Schrauben M4x70 (ABWEICHUNG). Verbrauchsmaterial kommt von Reichelt. Die offenen Fragen W3, W4, W6, W7 und W8 entfallen. | 2026-12-24 |
