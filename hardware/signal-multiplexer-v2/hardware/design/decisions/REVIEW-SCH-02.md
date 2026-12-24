# REVIEW-SCH-02: Sind die Lösungen für R-05 bis R-11 richtig gewählt?

## Aufgabe für Fable

Entscheide die Fragen F1 bis F7, bevor das Layout geändert wird. Ändere keine Datei. Suche aktiv nach Folgefehlern: falsche Draufsicht, zu wenig Treiberstrom, Schutzbauteile, die im Betrieb leiten, verletzte Regeln aus Konzept und Architektur.

## Anlass

Luis hat am 24.12.2026 die Annahme der sieben Befunde R-05 bis R-11 zurückgenommen: „versuch mal lieber die ich jetzt gerade angenommen habe, nochmal zu verbessern. Die 7, anstatt dass ich sie angenommen habe". Für LAST erlaubt Luis XT60 statt XT30 („Ja, XT60 für LAST"). Das weicht von L9 im Konzept ab. PSU-A und PSU-B bleiben XT30.

## Vorschlag

Datenblätter: `<S>/v2/dl/<Name>/<Name>.pdf` mit Text daneben (`<S>` steht im Auftrag), übrige in `datasheets/`. Bestand abgefragt am 24.12.2026 (Katalog JLCPCB).

| Befund | Heute | Vorschlag | Auslastung danach |
|---|---|---|---|
| R-05 | K801 Omron G5LE-14 DC5, 8 A bei 30 V DC | Hongfa HF2150-1A-5DE, C87365, 804 Stück: 20 A bei 30 V DC, Spule 27 Ω ±10 % | 8 A von 20 A = 40 %. F801 (12 A träge) schützt das Relais jetzt |
| R-06 | R611, R711 1,2 kΩ 1206 bei 61 % | 1210, 0,5 W: UNI-ROYAL 1210W2F1201T5E, C474217, 6805 Stück | 152 mW von 500 mW = 30 % |
| R-07 | J801, J802 XT30 bei 53 % | J801 = XT60PW-M (C98732, 11676 Stück, 35 A), J802 = XT60PB30-F stehend (C19268038, 6699 Stück, 20 A) | 23 % und 40 % |
| R-08 | LAN ohne Schutzbauteil | D1201 bis D1204 = Nexperia PESD5V0F1BL (C45961, 54327 Stück, 0,4 pF, 5,5 V) je Leitung LAN_TX_P, LAN_TX_N, LAN_RX_P, LAN_RX_N nach GND, zwischen Buchse und den Bauteilen vor U1201 | – |
| R-09 | LAN_SCK auf L4 läuft bei x = 156,96 mm an der Kante der +5V-Fläche auf L3 (x = 156,4 mm) entlang | +5V-Fläche auf L3 endet zwischen y = 79 und 113 mm bei x = 148 mm. Dort hängt kein +5V-Anschluss. Der Rest füllt sich mit GND | – |
| R-10 | C1001 3,0 mm, C910 3,6 mm vor der Plattenkante | C1001 nach (193,95; 75,7), C910 nach (140,2; 134,15): beide ≥ 5 mm | – |
| R-11 | D903 SMAJ5.0A: Sperrspannung 5,0 V, Schiene bis 5,1 V | SMAJ6.0A (MDD, C364284, 63328 Stück), gleiche Bauform: Durchbruch 6,67 bis 7,37 V statt 6,40 bis 7,00 V, Klemmung 10,3 V statt 9,2 V beim jeweiligen Nennstoß | 5,1 V von 6,0 V |

**Relais in der Draufsicht.** Das Datenblatt zeigt die Bohrungen in der Unteransicht. Gespiegelt und gedreht ergibt sich: Kontakte bei (0; 0) und (−2,54; −17,8), Spule bei (−15,24; −3,8) und (−15,24; −14,0), Bohrungen 2,1 und 1,1 mm. Das Bild stimmt mit `Relay_THT:Relay_SPST_RAYEX-L90AS` der KiCad-Bibliothek überein (Kontakt 14 bei (17,74; 8,9), 13 bei (15,2; −8,9), A1 und A2 bei (2,54; ∓5,1)), nur hat dort die Kontaktbohrung 1,6 mm. Eigenes Footprint `mux:Relay_SPST_Hongfa-HF2150-1A` mit 2,1 mm.

**Spulenstrom.** 5,0 V an 27 Ω −10 % sind 206 mA (typisch 185 mA). K801 hängt schon an zwei parallelen Ausgängen von U1106 (TPIC6B595, je 150 mA dauerhaft). Mehrstrom auf VCOIL gegenüber heute rund 105 mA, +5V steigt von 1,87 auf 1,97 A von 4 A.

**Neue Anordnung im Lastbereich** (Platinenkoordinaten in mm, Lagen L1 und L4 je Netz parallel mit Via-Feld wie bisher):

- K801 um 270° gedreht, Körper x 97,8 bis 125,2 und y 81,5 bis 113,3. Kontakte unten: LD_F bei (103,1; 103,2), LD_OUT bei (120,9; 100,7). Spule oben: DRV_K801 bei (106,9; 88), VCOIL bei (117,1; 88).
- Der obere Teil des Relaiskörpers liegt über dem 3-mm-Graben zwischen PGND und GND (y 84 bis 87) und über GND. Kupfer und Graben bleiben, wie sie sind. JP801 rückt um 1,9 mm nach links.
- F801 senkrecht bei (101,2; 117,3), D801 waagerecht daneben, J801 bündig an der Unterkante (Pads bei y = 123,65), J802 rechts daneben, um 90° gedreht (LD_OUT-Pad oben, PGND-Pad unten).
- LED-Zweig D802, D803, R801 links oben neben dem Relaiskörper.

## Fragen

| Nr. | Frage |
|---|---|
| F1 | Ist HF2150-1A-5DE das richtige Relais (Schaltleistung bei 30 V DC, Mindestlast, Spule an U1106 warm und kalt, Anzugsspannung hinter Not-Halt und TPIC-Restspannung, Lebensdauer)? Stimmt die Draufsicht? |
| F2 | Sind XT60PW-M und XT60PB30-F richtig, samt Polung (Pad 1 = PGND, Pad 2 = Plus) und Bohrungen nach Datenblatt? |
| F3 | SMAJ6.0A oder eine andere Lösung für D903? Was muss an der 5-V-Schiene überleben? |
| F4 | Vier Einzeldioden PESD5V0F1BL auf der PHY-Seite des Übertragers: richtig nach W5500-Referenz, Pegel und Kapazität? Lage vor oder hinter C1213/C1214? |
| F5 | L3-Kante bei x = 148 mm und Teileverschiebungen R-10: Folgen? |
| F6 | Anordnung im Lastbereich, Relaiskörper über dem Graben: zulässig? Strompfad und Masserückleiter in Ordnung? |
| F7 | Was ändert sich sonst (Strombudget, F902, D904, U901, Notizen im Schaltplan, Anforderungen aus dem Konzept, Firmwarepflichten)? |

## Antwortformat

Je Frage: **Status** (decided | questions), **Wahl**, **Begründung** mit Beleg, **Sicherheit**. Dazu eine Fehlerliste: Nr., Schwere (blockierend, wichtig, klein), Befund, Beleg oder Rechnung, konkrete Änderung.

## Ergebnis (Fable, 2026-12-24)

Urteil: Die Vorschläge tragen, das Layout kann nach vier Korrekturen starten. Blockierend ist nichts.

| Frage | Status | Wahl | Sicherheit |
|---|---|---|---|
| F1 | decided | HF2150-1A-5DE. K801 kommt an alle fünf freien Ausgänge von U1106 statt an zwei. Draufsicht stimmt | hoch für Lage und Schaltleistung, mittel für den warmen Wiederanzug |
| F2 | questions | Beide Stecker passen in Maß und Strom. Die Polung ist in keinem Datenblatt mit Plus und Minus bezeichnet | hoch für Maße, niedrig für Polung |
| F3 | decided | SMAJ6.0A | hoch |
| F4 | decided | Vier PESD5V0F1BL direkt an den Stiften der Buchse, nach GND und nicht an den Schirm | mittel |
| F5 | decided | Wie vorgeschlagen | hoch |
| F6 | decided | Zulässig, mit Prüfung von Rückleiter und Abstand zu GND | mittel |
| F7 | decided | Unterlagen nachziehen, sonst keine Bauteiländerung | hoch |

**Rechnung zum Relais (F1).** Warm (40 °C Umgebung, rund 40 K Eigenerwärmung) braucht der Wiederanzug 4,59 V. Mit zwei Ausgängen (2,85 Ω) liegen 4,47 V an der Spule, mit fünf (1,14 Ω) 4,72 V. Kalt fließen höchstens 188 mA, je Ausgang also unter 40 mA von erlaubten 150 mA.

| Nr. | Schwere | Befund | Umsetzung |
|---|---|---|---|
| 1 | wichtig | Warmer Wiederanzug mit zwei Ausgängen nicht sicher | K801 hängt an den Pins 4, 5, 6, 16 und 17 von U1106. K506 wechselt von Pin 6 auf Pin 15. Am Muster warm bei 4,8 V prüfen |
| 2 | wichtig | Polung XT60 nicht belegt | Geklärt, siehe unten. Plus und Minus stehen im Aufdruck neben den Pads |
| 3 | wichtig | Keine DRC-Regel für LD_* gegen GND | Regel „Lastpfad zu GND" mit 3 mm in `mux-v2.kicad_dru` |
| 4 | wichtig | Rückleiter J801.1 nach J802.1 ohne Nachweis | Stromnachweis mit `generator/pdn.py` |
| 5 | wichtig | Kontakt AgCdO enthält Cadmium | Als Punkt in R-12 geführt. Für den Eigengebrauch nicht sperrend |
| 6 | klein | Mindestlast unbekannt | Messung am Muster in `Teststrategy.md` |
| 7 | klein | Spulenstrom ohne Treiberwiderstand gerechnet | 188 mA statt 206 mA in den Unterlagen |
| 8 | klein | JP801 nur 0,45 mm neben dem Relaiskörper | JP801 und R802 um 0,55 und 0,6 mm nach links, Abstand 1 mm |
| 9 | klein | XT60 nur 100 Steckzyklen | Hinweis in `README.md`: Adapterkabel gesteckt lassen |
| 10 | klein | 0,5 W des 1210-Widerstands nicht belegt | Belegt: Im Reihendatenblatt von UNI-ROYAL (`datasheets/UNI-ROYAL_0603WAF_1206W4F.pdf`, Abschnitt 2.2) steht W2 im Code 1210W2F1201T5E für 1/2 W |

**Polung (Nr. 2), Prüfung durch den Hauptagenten.** Die Maßzeichnung des XT60PW-M (Version 2025V0) zeigt Ansicht von oben und Steckfläche in Projektion nach Methode 1. Die abgeschrägte Seite gehört, von oben gesehen und mit der Steckfläche nach oben gedreht, zum linken Stift. Das ist im KiCad-Footprint `AMASS_XT60PW-M` das Pad 1, dort mit „−" bezeichnet. Beim stehenden XT60 (`AMASS_XT60-F_1x02_P7.20mm_Vertical`) liegt Pad 1 ebenfalls an der abgeschrägten Seite. Beide Stecker haben damit Pad 1 = PGND an der Schräge und Pad 2 = Plus an der geraden Seite, so wie es bei XT60 üblich ist. Vor dem ersten Anschließen am Muster mit dem Durchgangsprüfer gegen das Kabel prüfen.
