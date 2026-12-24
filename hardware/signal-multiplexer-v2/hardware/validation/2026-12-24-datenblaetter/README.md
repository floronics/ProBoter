# Datenblätter: Nachtrag und Abgleich (F-29)

Stand 24.12.2026. Luis hat das Herunterladen der neun Datenblätter am 24.12.2026 erlaubt. Quelle ist je Teil der Link aus [bestand.csv](../2026-12-24-sourcing/bestand.csv) (`jlcpcb.com`). Größe und Prüfsumme stehen in [datenblaetter.csv](../../design/datenblaetter.csv).

**Ergebnis:** Alle verglichenen Teile passen zum Schaltplan, die Platine bleibt unverändert (sha256 `a647fafb…`). 94 von 96 Bauteiltypen haben ein passendes Datenblatt. Es fehlt für C905 und C1215.

## Neun Teile aus F-29

Verglichen ist die Netzliste aus KiCad 10 mit dem Pinbild im Datenblatt. Den Abgleich hat Claude gemacht, eine Gegenlesung durch Fable steht aus.

| Teil | Einsatz | Pinbelegung im Datenblatt | Schaltplan | Grenzwerte gegen Bedarf |
|---|---|---|---|---|
| 74AHCT125S14-13 | U1002 | 1, 4, 10, 13 Freigabe (aktiv Low), 2/5/9/12 Eingang, 3/6/8/11 Ausgang, 7 GND, 14 VCC | gleich. Freigaben an GND, Eingang 4 an GND, Ausgang 4 offen | 4,5 bis 5,5 V an +5V. Eingänge TTL, 3,3 V vom Pico reichen |
| SMCJ12A | D505 | Balken = Kathode, einseitig | Pin 1 (K) an GEN_CP, Pin 2 (A) an GEN_CN | Sperrt bis 12 V, Durchbruch 13,3 bis 14,7 V, höchstens 19,9 V bei 75,4 A |
| SMBJ28A | D902 | Balken = Kathode, einseitig | Pin 1 (K) an V24_D, Pin 2 (A) an GND24 | Sperrt bis 28 V bei 24 V Betrieb. Klemmt bei höchstens 45,4 V (13,3 A), Kondensatoren dahinter 50 V |
| SS54 | D901 | Balken = Kathode | Pin 1 (K) an V24_D, Pin 2 (A) an V24_FU | 40 V, 5 A. Bedarf 24 V, höchstens 1,2 A |
| SS34 | D904, D1001 | Balken = Kathode | D904: K an VCOIL, A an GND. D1001: K an VSYS, A an +5V | 40 V, 3 A. Bedarf 5 V |
| BAT54S | D101, D201, D301, D401 | 1 Anode, 2 Kathode, 3 Mitte | 1 an GND, 2 an +3V3, 3 am Signal | 30 V, 200 mA dauernd. Bedarf höchstens 18,8 mA |
| BAV199LT1G | D102, D202, D302, D402 | 1 Anode, 2 Kathode, 3 Mitte | 1 an GND, 2 an +3V3, 3 am Signal | 70 V, 215 mA, Leckstrom höchstens 5 nA bei 25 °C. Bedarf 3,3 V, Strom durch 22 kΩ begrenzt |
| MMBT3906LT1G | Q603, Q703 | 1 Basis, 2 Emitter, 3 Kollektor | gleich | 40 V, 200 mA dauernd, 800 mA Spitze. Gate-Versorgung 12 V |
| JFC2410-1200TS | F901 | ohne Polung | – | 2 A träge, 250 V, 35,6 mΩ. Körper 6,1 × 2,5 mm passt auf die Pads (1,96 × 3,15 mm, Mitte ±2,455 mm) |

## Hinweise zu den neun Teilen

- **BAV199:** Das KiCad-Symbol `Diode:BAV99` nennt Pin 1 „K“ und Pin 2 „A“, das Datenblatt sagt es umgekehrt. Die Zeichnung des Symbols und die Verdrahtung stimmen mit dem Datenblatt überein, nur die Pin-Namen sind vertauscht. Keine Änderung nötig.
- **24-V-Eingang:** Das Datenblatt des Wandlers nennt 9 bis 36 V und keinen Stoßwert. Der Hersteller empfiehlt einen Varistor 20D470K (47 V). Die SMBJ28A klemmt tiefer.
- **JFC2410-1200TS:** Das PDF ist inhaltsgleich mit `JFC2410-1800TS.pdf`, das schon vorlag. Die Reihe steht in einem gemeinsamen Datenblatt.
- **MMBT3906:** Basis-Emitter verträgt in Sperrrichtung nur 5 V, der Treiberknoten an der Basis steht im eingeschalteten Zustand auf etwa 12 V. D611 und D711 (1N4148W, Anode am Gate, Kathode am Emitter) sperren den Weg vom Emitter zum Gate. Es fließt deshalb nur Leckstrom, die Schaltung ist zulässig. Die beiden Dioden dürfen nicht entfallen.

## Weitere 52 Bauteiltypen

F-29 nennt neun fehlende Datenblätter. Das war nur der Teil, der im Review auffiel: Von allen 96 Bauteiltypen der Platine hatten danach noch 52 keines. Luis hat das Herunterladen am 24.12.2026 erlaubt („Ja, alle laden"), Quelle ist wieder der Link aus [bestand.csv](../2026-12-24-sourcing/bestand.csv). Es sind 18 verschiedene Dateien, weil Widerstände und Kondensatoren gemeinsame Datenblätter haben.

**Ergebnis:** 94 von 96 Bauteiltypen haben jetzt ein passendes Datenblatt. Alle verglichenen Teile passen zum Schaltplan. Für die zwei Kondensatoren mit 2 kV (C905, C1215) verlinkt JLCPCB ein Datenblatt, das nur bis 50 V reicht.

| Teil | Einsatz | Angabe im Datenblatt | Bedarf und Schaltplan |
|---|---|---|---|
| BAV99,215 | D506 | 1 Anode, 2 Kathode, 3 Mitte. 100 V | 1 an GND, 2 an +5VA, 3 am Signal |
| 1N4148W | D609 bis D611, D613, D709 bis D711, D713, D803 | 1 Kathode, 2 Anode. 75 V, 150 mA dauernd, 1 A für 1 ms | gleich. An 5 V und 12 V |
| BZT52C15 | D605, D606, D612 und D705, D706, D712 | Balken = Kathode. 14,25 bis 15,75 V, 500 mW | Pin 1 = Kathode. D605, D606, D705, D706 schützen die Gate-Versorgung von 12 V. D612 und D712 begrenzen die Abschaltspannung der Relaisspulen |
| SMAJ5.0A | D903 | Balken = Kathode. Sperrt bis 5 V, Durchbruch 6,4 bis 7,0 V | K an +5V, A an GND. Leckstrom bei 5 V bis 0,8 mA |
| KT-0603R | D607, D608, D707, D708, D802, D905, D1002 | 25 mA, 1,8 bis 2,4 V. **Pin 1 = Anode, Pin 2 = Kathode** | 1 bis 3 mA. Kathode auf Pad 1 des Footprints, siehe Hinweis unten |
| RE2512F3R010 | R603, R703 | 10 mΩ, 1 %, 3 W bis 70 °C | 0,64 W bei 8 A |
| JK-nSMD050-30 | F902 | 30 V, hält 0,5 A und löst bei 1 A aus (25 °C), 0,15 bis 1 Ω | 5 V für alle vier HEAD-Stecker, siehe Hinweis unten |
| FXL0630-100-M | L901 | 10 µH, Sättigung 4,9 A, thermisch 3,8 A, 68 mΩ, 30 V | Höchstens 1,2 A bei 24 V |
| GZ1608D601TF | FB501, FB1201 | 600 Ω, 200 mA, 0,45 Ω | FB1201: W5500 mit 132 mA (typisch, kein Höchstwert angegeben), 0,06 V Abfall |
| EEEFT1H331AP | C904 | 330 µF, 50 V, 900 mA Wechselstrom, 0,12 Ω | 24 V. Pads decken die Empfehlung ab |
| RVT50V100M6X8 | C902 | 50 V, Bauform 6,3 × 7,7 mm. Kein Wert für den Wechselstrom | 24 V, sitzt vor dem Filter |
| RVT1A471M0607 | C906 | 470 µF, 10 V, 6,3 × 7,7 mm, 187 mA Wechselstrom | 5 V |
| TS-1187A-B-A-B | SW1001 | 12 V, 50 mA. A und B verbunden, C und D verbunden | Pads gleich verteilt: obere Reihe RUN, untere Reihe GND |
| Widerstände 0603WAF, 1206W4F, RC1206 | 24 Typen | 0603: 75 V, 0,1 W. 1206: 200 V, 0,25 W | Höchste Last 0603: 42 mW (R102 und gleiche). 1206: 152 mW (R611, R711 bei 13,5 V), 94 mW (R601, R602), 41 mW (R103) |
| Kondensatoren Samsung, Yageo, Fenghua bis 100 V | 13 Typen | 16 bis 100 V | Jeder liegt höchstens bei etwa der Hälfte seiner Nennspannung |

## Hinweise zu den 52 Typen

- **LED KT-0603R:** Das Datenblatt zählt Pin 1 als Plus, das KiCad-Symbol und die Prüfliste zählen Pin 1 als Kathode. Schaltplan und Footprint sind richtig. Die Vorschau von JLCPCB kann aber der Zählung des Herstellers folgen. Maßgeblich ist die grüne Markierung, sie zeigt die Kathode. In die [Bestellhinweise](../../fertigung/bestellhinweise.md) aufgenommen.
- **C905 (2,2 nF) und C1215 (1 nF), 2 kV:** Das verlinkte Datenblatt von Fenghua nennt in den Tabellen nur 6,3 bis 50 V. LCSC liefert dieselbe Datei (gleiche Prüfsumme), auch für sechs verwandte Typen mit 1 oder 2 kV. DigiKey und Mouser führen unter 1206B102K202NT ein Teil von Knowles Novacap, nicht das von Fenghua. Die 2 kV sind damit nur durch die Artikelnummer (Kennung 202 = 2000 V) und den Katalog von JLCPCB und LCSC belegt, nicht durch ein Datenblatt. Im Betrieb liegen an beiden nur kleine Spannungen. Die 2 kV sind Reserve für Störimpulse und stützen die Ausnahme beim Abstand an C905.
- **CL21B104KCFNNNE (C501, C602, C702):** Der Katalog von Samsung führt nur die Variante CL21B104KCFWPN. Die 100 V folgen aus dem Kennbuchstaben C, Bedarf sind 30 V.
- **HEAD-Versorgung:** Die PTC F902 gilt für alle vier Stecker zusammen. Das Datenblatt hat keine Kurve über die Temperatur. Bei 40 °C hält sie weniger als 0,5 A, und bei 0,5 A können bis zu 0,5 V abfallen. Bei einem aktiven Probe-Kopf später berücksichtigen.
- **RoHS:** 15 Teile, die DigiKey und Mouser von diesem Hersteller nicht führen, nennen RoHS im Datenblatt. Welche das sind, steht in [bauteile.md](../../produktakte/material/bauteile.md). Beim 0603B103K500NT hilft das Datenblatt nicht, es enthält keine Aussage zu RoHS.

## Ablage

Dauerhaft in Google Drive (geteilte Ablage Floronics): `05 Hardware/09_PROBoter/Multiplexer_v2_Datenblaetter/`, [Ordner öffnen](https://drive.google.com/drive/folders/1mTV5bXflowsdZTU9CnX21Uy-Zcv1HExP). Zugriff haben nur Mitglieder von Floronics. Die 76 Dateien dort sind per Prüfsumme mit dem Projektordner verglichen, ohne Abweichung.

## Nachtrag: Bauteile aus dem Umbau R-05 bis R-11

Luis hat das Herunterladen am 24.12.2026 erlaubt. Die Platine hat damit 100 Bauteiltypen, 98 haben ein passendes Datenblatt. Es fehlen weiter nur die zwei Kondensatoren mit 2 kV. D903 ist jetzt SMAJ6.0A, die Zeile SMAJ5.0A oben gilt für den alten Stand.

| Teil | Einsatz | Angabe im Datenblatt | Bedarf |
|---|---|---|---|
| HF2150-1A-5DE | K801 | 20 A bei 30 V DC, Spule 5 V, Kontakt mit Cadmium | 8 A bei 30 V |
| XT60PW-M | J801 | 35 A | 8 A |
| XT60PB-F | J802 | 20 A | 8 A |
| SMAJ6.0A | D903 | Sperrt bis 6,0 V, Durchbruch 6,67 bis 7,37 V, klemmt bei 10,3 V (Reihendatenblatt S. 2) | Schiene bis 5,1 V |
| PESD5V0F1BL | D1201 bis D1204 | 5,5 V, 0,4 pF, ohne Polung | 100BASE-TX |
| 1210W2F1201T5E | R611, R711 | 0,5 W (Reihendatenblatt) | 0,15 W |
