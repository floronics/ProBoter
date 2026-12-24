# Architektur mux-v2

Stand 24.12.2026, nach den Entscheidungen [REVIEW-ARCH-01](decisions/REVIEW-ARCH-01.md) und [REVIEW-SCH-02](decisions/REVIEW-SCH-02.md). Die verbindliche Netzliste steht in `../generator/spec.py`. Werte aus Datenblättern in `../datasheets/`, sonst als Rechnung oder Annahme gekennzeichnet.

## Netze und Massen

| Netz | Bedeutung |
|---|---|
| GND | SGND und Logik-GND aus dem Konzept, ein Netz (E9) |
| PGND | Rückleiter der drei Leistungspfade. Verbindung zu GND nur über 10 kΩ und einen offenen Lötjumper (E11) |
| GND24 | Masse des 24-V-Eingangs, isoliert (S8) |
| SHIELD_LAN | Schirm der RJ45-Buchse, nur über 1 nF/2 kV an GND (S7) |
| +5V, VCOIL | Wandlerausgang; VCOIL liegt hinter dem Not-Halt-Kontakt (Öffner) und versorgt alle Relaisspulen, die Optokoppler und beide Gate-Versorgungen (S6) |
| +3V3, +3V3A | 3,3 V aus dem Regler des Pico 2 (Grenze 300 mA); +3V3A gefiltert für ADC-Referenz und VTEST |
| VTEST | Prüfspannung 0,25 V gepuffert oder 3,3 V über 1 kΩ (D1, D6) |

## Signalpfad je Prüfspitze n

`J_Pn` → K1 (NC → K2, NO → Oszilloskop) → K2 (NC → K4, NO → K3) → K3 (NC = DMM HI, NO = DMM LO); K4 (NC → K5, NO = Generator); K5 (NC offen, NO = DIG).
Zweiter Pol: K1 legt die Oszilloskop-Leitung in Ruhe über 49,9 Ω an GND (E5), K2, K3, K_SHI, K_SLO und K_LOGND sind parallel geschaltet (E6), K4 und K5 bleiben offen.

- K_ISCA/K_ISCB liegen zwischen K1 und der Oszilloskop-Buchse 4/3. Der 49,9-Ω-Abschluss sitzt auf der Seite von K1 und belastet den Stromausgang nicht.
- K_LOGND legt DMM-LO über einen PTC (0,14 A, 60 V) an GND: Ein Firmwarefehler schließt keinen Knoten des Prüflings hart kurz.
- K_PRE nutzt beide Pole: Eingang und Ausgang des Vorverstärkers, in Ruhe eine direkte Brücke. Kontakte zum Oszilloskop: P1 3, P2 1, P3/P4 2 (E4).
- K_DMMSRC (HI und LO) → NC Prüfspitzen, NO → K_IQSEL → Shunt A (NC) oder B (NO).
- Kontaktwiderstand Prüfspitze → DMM höchstens 0,1 + 0,05 + 0,05 (K_SHI) + 0,05 + 0,1 = 0,35 Ω, es bleiben 0,15 Ω für Leiterbahnen (E3).

## Durchgangstest (4×)

Prüfspitze → BSP149 – 120 Ω – BSP149 (Sources am Widerstand, Gates über Kreuz) → Knoten mit BAT54S gegen 3V3/GND → SN74LVC1G3157 → GND (Ruhe) oder VTEST. Strombegrenzung I ≈ (|Vth| − 0,3 V)/120 Ω. SPICE mit Messzweig bei ±30 V: höchstens 16,6 mA (|Vth| = 2,1 V, 25 °C) und 18,8 mA bei 100 °C (< 20 mA, D5), dauerfest bis ±30 V. Schleifenwiderstand 130 bis 147 Ω. ADC-Abgriff **hinter K5** (sonst wäre E2 verletzt) über 22 kΩ (1206), BAV199 gegen GND und +3V3, 1 kΩ und 10 nF an MCP3208 CH0–3, Zeitkonstante 0,23 ms. VTEST wählt ein zweiter 1G3157: 0,25 V aus dem Puffer (Ruhe) oder 3,3 V über 1 kΩ. CH4–7: Reserve-Eingänge der HEAD-Stecker über 10 kΩ.

## Generator-Eingang

K4 → PTC 60 V/0,14 A → Buchse. An der Buchse klemmt eine Brücke aus 4 × ES1JW mit SMCJ12A in der Diagonale: sperrt bis über ±12 V, Kapazität 7 pF bei 4 V (Datenblatt), etwa 15 pF bei 0 V (Schätzung, am Muster messen) (E8).

## Vorverstärker ×100 (K_PRE)

100 nF/100 V → 1 kΩ → BAV99 → OPA2365, 2 Stufen ×10 (2,7 kΩ/300 Ω, 22 µF, 22 pF) mit Arbeitspunkt 2,5 V → 1 µF → 49,9 Ω → Oszilloskop 1. SPICE: 39,9 dB, 43 Hz bis 1,16 MHz (M10).

## Leistungspfade

PSU-A/B: XT30-Stecker → Sicherung → SMCJ33A, 1000 µF/50 V, 2 × 2,4 kΩ in Reihe, Zusatzanschluss → K_PSU (G5LE-14) → N-MOSFET 60 V (High-Side) → Knoten mit SMCJ33A (klemmt, dient als Freilauf) → 10 mΩ mit INA240A1 → 10 Ω (4 × 10 Ω 0,1 % in 2s2p, 1 W), überbrückt durch K_BYP (NC) und zwei antiparallele S10MC → XT30-Buchse. Hinter dem 10-Ω-Shunt nimmt nichts Strom auf (M3).
LAST: XT60 → Sicherung 12 A T (trägt dauerhaft 9 A) → SMCJ33A → K_LOAD (HF2150-1A-5DE, 20 A bei 30 V DC) → XT60. K_LOAD zieht warm (40 °C Umgebung, Spule 40 K wärmer) erst ab 4,59 V sicher an. Deshalb liegen fünf Ausgänge von U1106 parallel, an der Spule bleiben 4,72 V (REVIEW-SCH-02 F1).

- Abfall bei 5 A, Grenzwerte: 2 Relais je 100 mΩ, FET 5 mΩ, Shunt 10 mΩ, Sicherung 6,3 A etwa 12 mΩ, Bahnen und Stecker etwa 15 mΩ → 242 mΩ → 1,21 V (≤ 1,3 V, M9). PSU-B: Sicherung 2,5 A mit 45 mΩ, bei 2 A unkritisch.
- DMM-Abgriffe am 10-Ω-Shunt über je 1 kΩ, direkt am Shunt. Fehler bei 10 MΩ: 0,02 %.
- Gate-Versorgung schwebend: B0512S-1WR3 aus VCOIL, Bezug Source, Vorlast 1,2 kΩ, Zener 15 V. Begründung: Eine P-Kanal-Stufe hat bei 1 bis 5 V Eingangsspannung zu wenig Gate-Spannung.
- Ansteuerung: TPIC-Ausgang → LTV-817S → Treiberknoten (10 kΩ gegen Source) → Gate-Widerstand (18 kΩ, per Lötjumper 5,6 kΩ und 2,2 kΩ parallel) → Gate mit Zener 15 V. MMBT3906 mit 1N4148W entlädt das Gate in 10 µs und verhindert ungewolltes Einschalten, wenn K_PSU auf den geladenen Elko schließt (SPICE: 0,7 V statt 2 V am Ausgang). Ohne VCOIL sperrt der Schalter.
- Schutz der Überbrückung (M5): LM393 vergleicht den INA-Ausgang mit 98 mV (= 0,49 A ± 25 mA) → 74HC74 an 3,3 V, Überstrom wirkt auf den vorrangigen Rücksetzeingang → AO3400A in Reihe zur Spule von K_BYP öffnet → Ruhekontakt schließt. Freigabe nur per steigender Flanke (BYP_RST); ein hängender Pegel kann den Schutz nicht blockieren. 1 µF am Rücksetzeingang hält den Speicher nach dem Einschalten zurückgesetzt. 1N4148W + 15-V-Zener über der Spule begrenzen auf 21 V.

## Steuerung

Pico 2 H auf Buchsenleisten, 74AHCT125 hebt SER, SRCK und RCK auf 5 V (keine Rückspeisung bei USB-Betrieb), 6 × TPIC6B595 (48 Ausgänge: 28 Signalrelais, 4 Leistungsrelais mit je 2 Ausgängen parallel, K_LOAD mit 5 Ausgängen parallel, 4 HEAD, 2 Schalter, 1 Reserve). G# hat 10 kΩ gegen 5 V. Zwei AO3400A in Reihe ziehen G# auf Low: einer am Pegel OUT_EN, einer an einem Speicher (74HC74), den ein Ausfall von VCOIL löscht und nur eine neue Flanke von OUT_EN setzt. Nach dem Not-Halt zieht kein Relais von selbst an (S3, S6). Pull-downs 4,7 kΩ wegen RP2350-Erratum E9. SER OUT des letzten Bausteins geht über einen Teiler zurück (S4). VCOIL über einen Teiler zurück (S6). Schottky GND → VCOIL als Freilauf beim Not-Halt.

LAN: vier Dioden PESD5V0F1BL (0,4 pF, 5,5 V, D1201 bis D1204) von LAN_TX_P, LAN_TX_N, LAN_RX_P und LAN_RX_N nach GND, direkt an den Stiften der Buchse. Die Pegel bleiben unter 4,7 V.

| GPIO | Funktion | GPIO | Funktion |
|---|---|---|---|
| 0 | Status-LED | 10–13 | SPI1: SCK, MOSI, MISO, CS → MCP3208 |
| 2, 3, 4 | SER, SRCK, RCK | 15 | VTEST_SEL (3,3 V) |
| 5 | OUT_EN (G#) | 16–21 | SPI0: MISO, CS, SCK, MOSI, RST, INT → W5500 |
| 6 | SER_RB (Rücklesen) | 22 | VCOIL_OK |
| 7, 8, 9, 14 | DIG1–DIG4 | 26, 27, 28 | BYP_EN_A, BYP_EN_B (Zustand lesen), BYP_RST (Flanke) |

## Versorgung

24 V → Klemme → Sicherung 2 A T → SS54 (Verpolschutz) → SMBJ28A → LC-Filter → DEXU 5 V/4 A, 1,5 kV isoliert → +5V. Bedarf im ungünstigsten Fall: 28 Signalrelais und 4 Leistungsrelais 909 mA, K_LOAD 188 mA, Logik, LAN und Verstärker 250 mA, Gate-Versorgungen 80 mA, LEDs 40 mA, HEAD 500 mA (PTC) → 1,97 A.

## Pflichten der Firmware

1. Nach dem Start 48 Nullen schieben und RCK takten, erst danach OUT_EN setzen.
2. Internen Watchdog des RP2350 aktivieren. Ohne ihn bleibt bei hängender Firmware der letzte Relaiszustand stehen, dann wirken nur noch der Not-Halt und der Überstromspeicher.
3. Reihenfolge Einschalten: K_PSU, dann Halbleiterschalter. Ausschalten umgekehrt.
4. Durchgangstest: Kurzschluss-Abgleich und Differenz beider Prüfspitzen, 3,3-V-Testspannung nur auf ausdrücklichen Befehl (D6).
5. K_LOAD nur stromlos schalten: zuerst die elektronische Last ausschalten, dann das Relais. Der Kontakt darf 20 A bei 30 V DC schalten, stromlos hält er aber deutlich länger. Die Prüfsoftware begrenzt den Strom der Last auf höchstens 8 A (L5). Schaltzeiten: 15 ms Anzug, 10 ms Abfall. Alle fünf Bits von K_LOAD in U1106 (DRAIN0, 1, 2, 6, 7) immer gemeinsam setzen, K506 liegt auf DRAIN5.
6. GP26 und GP27 (BYP_EN_A, BYP_EN_B) nur als Eingang verwenden. R1021 und R1022 (10 kΩ) schützen den Überstromspeicher, falls die Firmware sie doch als Ausgang schaltet.
7. Nach Not-Halt oder Ausfall von VCOIL die Ausgänge nur mit einer neuen steigenden Flanke an OUT_EN freigeben, vorher 48 Nullen schieben.
8. Durchgangstest: Schwellen mit 120 Ω rechnen. An der abgeschlossenen Prüfspitze liegen etwa 127 mV bei 0 Ω, 122 mV bei 10 Ω und 92 mV bei 100 Ω. Mindestens 1,2 ms (fünf Zeitkonstanten) warten, bevor der ADC liest.

## Lagen (entschieden, REVIEW-ARCH-01 F3)

JLCPCB 4 Lagen 1,6 mm, 1 oz außen: L1 Bauteile und 50-Ω-Leitungen, L2 durchgehend GND (unter der Leistungszone PGND), L3 VCOIL, +5V und langsame Signale, L4 Signale, GND-Füllung und Testpunkte.

- Leistungszone: L1 und L4 als parallele Flächen mit Via-Feldern, L3 dort kein Hauptstrompfad. 8 A brauchen außen etwa 4 mm Breite bei 1 oz.
- PGND-Insel auf L2 mit 3 mm Abstand zu GND. Über den Spalt gehen nur Kelvin-, Spulen-, Optokoppler- und DMM-Leitungen. INA240, LM393 und 74HC74 stehen auf der GND-Seite.
- Keine 50-Ω-Leitung über einem Spalt. DMM-Zweig ab K2 mindestens 1 mm breit. Mindestens 6 cm² Kupfer je BSP149-Paar am Drain.
- Bekannte Einschränkungen: Ein Prüfling ohne GND-Verbindung liegt durch den Eigenstrom des INA240 bis 4 V über GND. Die antiparallelen S10MC verfälschen Ruheströme bei 20 mA um höchstens etwa 0,05 %.
