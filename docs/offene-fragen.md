# Offene Fragen

Sammelstelle für Fragen an SCHUTZWERK, die Werkstatt und andere Ansprechpartner.
Beantwortete Fragen mit Antwort und Datum unten unter **Erledigt** ablegen.

Status: `offen` · `gefragt` (wartet auf Antwort) · `erledigt`

## SCHUTZWERK

| # | Frage | Kontext | Status | Datum |
|---|-------|---------|--------|-------|
|   |       |         |        |       |

## Werkstatt (Hochschule)

| # | Frage | Kontext | Status | Datum |
|---|-------|---------|--------|-------|
| W3 | Ist Silberstahl Ø4 mm für 4 Stäbe mit 70 mm vorrätig, und kann die Werkstatt an 1 Ende ein Gewinde M3 schneiden (12 mm lang)? | ABWEICHUNG: Das CAD zeigt 8 Stäbe mit M4. Die 4 Stäbe lösen die Y-Endschalter aus. Ersatz: RS 682-810. | offen | 2026-12-23 |
| W4 | Sind Lötzinn, Schrumpfschlauch, Kabelbinder und Schraubensicherung vorrätig? | Verbrauchsmaterial für den Aufbau. | offen | 2026-12-23 |
| W6 | Passt die Zeichnung für die 12 Messing-Zylinder der Kalibrierplatte, und bis wann sind die Zylinder fertig? | Zeichnung: `CAD_Messingzylinder_Kalibrierplatte_Entwurf_2026-12-23.pdf`. Die Werkstatt besorgt das Messing. | offen | 2026-12-23 |
| W7 | Kann die Werkstatt die Kontaktscheibe aus Messing 0,8 mm fertigen? | ABWEICHUNG. Sie erdet den Netzschalter. Zeichnung: `CAD_Kontaktscheibe_PE_Entwurf_2026-12-23.pdf`. Erst nach der Messung der Schaltermutter fertigen. | offen | 2026-12-23 |
| W8 | Kann die Werkstatt die Gewinde in den Profilenden schneiden? | 28 × M6 im Rahmen, 16 × M6 in den Trägern der X-Schlitten. Bei den 4 Profilen 80x16S den Kern zuerst von Ø4,2 auf Ø5,0 mm aufbohren. Liste: Blatt „zu fertigen“. | offen | 2026-12-23 |

## Sonstige

| # | Frage | Ansprechpartner | Status | Datum |
|---|-------|-----------------|--------|-------|
| O1 | Fertigt der Shop Bohrungen von Ø2,5 bis Ø4,5 mm in Aluminium mit 5 mm Dicke? Es sind 104 Bohrungen je Motorplatte und 24 je Seitenplatte. | laserteile4you.de | offen | 2026-12-23 |
| O2 | Ist der 230-V-Teil des Verdrahtungsplans korrekt? | Elektrofachkraft (vorhanden) | offen | 2026-12-23 |
| O3 | Hat die Crimpzange 19053 ein Sechskant mit 2,67 mm für den Schirm? Der BNC-Stecker Telegärtner J01000B0018 braucht dieses Maß für RG-178. | WiMo, vor der Bestellung klären | offen | 2026-12-23 |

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
| W1 | Können die Motorplatten in der Werkstatt gefertigt werden? | Nicht mehr nötig: Motorplatten X/X2 und Seitenplatten werden extern bei laserteile4you.de gelasert (Stahl oder Alu, 5 mm). Die Werkstatt schneidet nur Schubladenplatte und Rückwand zu. | 2026-10-28 |
| W2 | Welche Schrauben und Muttern der Liste sind in der Werkstatt vorrätig? | Keine. Alle 9 Sorten kommen von DOLD. Artikelnummern und Links stehen in `bom/Bauteilliste.xlsx`. | 2026-12-23 |
| W5 | Gibt es eine Crimpzange für BNC-Stecker an Koaxkabel RG-178? | Nein. Die Crimpzange WiMo 19053 steht in `bom/Bauteilliste.xlsx`. Die Backenmaße sind noch offen, siehe O3. | 2026-12-23 |
| W8 | Gibt es eine Crimpzange für JST XH? | Nein. Die Crimpzange SN-01BM steht in `bom/Bauteilliste.xlsx`. | 2026-12-23 |
| W9 | Kann die Werkstatt die Abdeckungen aus Acrylglas bohren und aussägen? | Ja, die Werkstatt kann bohren. Nötig sind 8 Löcher Ø6 mm und 4 ausgesägte Aussparungen 4 × 19 mm (ABWEICHUNG). Zeichnung: `CAD_Acrylglas_Abdeckungen_Entwurf_2026-12-23_ABWEICHUNG.pdf`. | 2026-12-23 |
