# Konzept Multiplexer-Platine v2 (ProBoter)

Stand: 23.12.2026

Die Originalplatine von SCHUTZWERK (Gerber 1.1) hat laut Schaltplan, Layout und Stückliste Fehler, die ihre Funktion verhindern. Dieses Konzept beschreibt eine eigene, neue Platine v2. Das Original bleibt unverändert in hardware/signal-multiplexer/. Die v2 bekommt den Ordner hardware/signal-multiplexer-v2/. Sie verbindet jede der 4 Prüfspitzen mit Oszilloskop, Multimeter, Signalgenerator oder Durchgangstest. Labornetzteil und elektronische Last laufen über eigene Stromanschlüsse. Die Platine misst dort auch den Einschaltstrom und den Ruhestrom des Prüflings. Der Testrechner steuert sie über LAN.

Das Dokument ist die Vorgabe für die Entwicklung in KiCad. **MUSS** ist Pflicht, **SOLL** ist eine Empfehlung. *Annahme* kennzeichnet Werte, die noch niemand gemessen oder bestätigt hat.

**ABWEICHUNG vom Original:** Das Konzept ändert die Entscheidung „JLCPCB fertigt das Board nach Gerber 1.1“. JLCPCB bleibt als Fertiger möglich.

## Fehler im vorhandenen Stand

### Hardware (Gerber 1.1)

| Nr. | Befund | Folge | Beleg |
| --- | --- | --- | --- |
| H1 | Die Stückliste nennt das Relais TE 6-1462037-3. Das ist der Typ IM44JR: **bistabil**, 1 Spule, 6 V. Zum Rücksetzen braucht die Spule −4,5 V. Die Schaltung liefert nur eine Polarität. | Das Relais schaltet einmal um und bleibt dann stehen. | `mux.csv`, `relay/ENG_DS_108-98001_Z.pdf`, [DigiKey](https://www.digikey.ch/en/products/detail/te-connectivity-potter-brumfield-relays/6-1462037-3/2398969) |
| H2 | Q6, Q8, Q9 und Q10 sind N-Kanal-MOSFETs. Ihre Source liegt an VTEST (5 V), ihr Gate erreicht höchstens 5 V. | Die Firmware kann den Testpfad nicht gezielt schalten. Die Body-Diode legt dauerhaft etwa 4,3 V an den Testpfad. Ein P-Kanal-Typ würde sperren, aber umgekehrt zur Firmware schalten. | `mux.kicad_sch`, `mux.kicad_pcb` |
| H3 | Den 6 Relaisspulen fehlen Freilaufdioden. | Spannungsspitzen belasten die Transistoren Q1 bis Q5 und Q7. | Netzliste `mux.xml` |
| H4 | Den Gates der Relaistreiber fehlen Pull-down-Widerstände. | Beim Einschalten und beim Flashen ist der Relaiszustand undefiniert. | Netzliste `mux.xml` |
| H5 | Der Durchgangstest arbeitet mit 5 V. | 5 V können Bauteile mit 3,3 V oder 1,8 V beschädigen. Schutzdioden leiten und täuschen Verbindungen vor. | `mux.kicad_sch`, Netz VTEST |
| H6 | Die DC-Buchse J6 liegt direkt an VCC, ohne Regler und ohne Verpolschutz. | Ein Netzteil mit 9 V oder 12 V zerstört die Platine. | `mux.kicad_sch` |
| H7 | Die Werte von R3, R10, RN1 bis RN3, C3 und C8 sowie die Typen der Dioden und MOSFETs fehlen. | JLCPCB kann das Board so nicht bestücken. | `mux.csv` |

H1 und H2 folgen aus den Unterlagen. Ob SCHUTZWERK andere Teile bestückt hat, ist offen (offener Punkt 6).

### Firmware und Software

| Nr. | Befund | Folge | Beleg |
| --- | --- | --- | --- |
| F1 | Der Vergleich `cmp` prüft nur die kürzere Länge. `releaseAll` trifft deshalb den Zweig `release`. | `releaseAll` meldet immer „invalid command“. | `messmux.ino` |
| F2 | Die Software sendet `getSwitchState`, die Firmware kennt `getSwitchStates`. Das passt nur wegen F1 zusammen. | Ein exakter Vergleich in neuer Firmware bricht die Software. | `usb_signal_multiplexer.py`, `messmux.ino` |
| F3 | `get_switch_state` indiziert die Coroutine vor dem `await`. | Ein Aufruf endet mit einem `TypeError`. Zurzeit ruft kein Code die Funktion auf. | `signal_multiplexer.py` |
| F4 | Beim Start verbindet die Firmware alle 4 Kanäle mit dem Testpfad. | Die Prüfspitzen sind nach dem Einschalten nicht getrennt. | `messmux.ino`, `setup()` |

### Konzept in der README

| Nr. | Aussage | Korrektur |
| --- | --- | --- |
| K1 | Jeder Kanal geht wahlweise auf SCOPE-A oder SCOPE-B. | B1 und B2 erreichen nur SCOPE-A. B3 und B4 erreichen nur SCOPE-B. Das Board hat 6 Relais (K1 bis K5 und K7). |
| K2 | GND bleibt fest, nur die Signalspitze wechselt zum Multimeter. | Das genügt für Spannungen gegen GND. Widerstand, Durchgang und Diode zwischen 2 Pads brauchen auch einen schaltbaren Anschluss LO. |
| K3 | Oszilloskop und Multimeter dürfen nie zusammen an einem Knoten hängen. | Das gilt für Widerstand, Durchgang, Diode und Kapazität. Bei Spannungsmessung stört das Multimeter mit 10 MΩ kaum. Die Trennung bleibt trotzdem Pflicht, weil sie Bedienfehler ausschließt. |
| K4 | Die Relaisstufen begrenzen die Bandbreite. | Das Koaxkabel belastet den Messpunkt viel stärker: 97 pF/m gegen wenige pF je Relais. |
| K5 | Power läuft über eine Prüfspitze. | Power läuft über eigene Stromanschlüsse. Damit sind alle 4 Prüfspitzen für Signale frei. |

## Vorhandene Laborgeräte

| Gerät | Modell | Stand | Schnittstelle | Grenzwerte für die Platine |
| --- | --- | --- | --- | --- |
| Oszilloskop | Rigol DS1074Z | im Laborbestand, per LAN gesteuert | LAN, USB | 4 Kanäle, 70 MHz, 1 MΩ parallel 15 pF, 300 Vrms CAT I ([Datenblatt](https://www.eliks.ru/upload/rigol/MSO_DS1000Z_DataSheet_EN.pdf)) |
| Multimeter | Siglent SDM4055A | im Laborbestand, per LAN gesteuert | LAN, USB | 1000 V DC, 2- und 4-Leiter-Messung, 1 mA Prüfstrom bis 2 kΩ, bis 4 V Leerlauf beim Durchgangstest ([Datenblatt](https://www.meilhaus.de/cosmoshop/default/articleMedia/siglent-sdm40x5a/de/Datasheet_Siglent_SDM4055A_en.pdf)) |
| Labornetzteil | Rigol DP831A | im Laborbestand, per LAN gesteuert | LAN, USB, RS232 | CH1 8 V / 5 A, CH2 30 V / 2 A, CH3 −30 V / 2 A ([Datenblatt](https://assets.testequity.com/te1/Documents/pdf/rigol/Rigol-DP831A-Specification.pdf)) |
| Elektronische Last | Rigol DL3021A | steht auf der Bestellliste des Testkonzepts, noch nicht bestellt | LAN eingebaut, USB, RS232 | 150 V, 40 A, 200 W ([Datenblatt](https://core-electronics.com.au/attachments/dl3000_datasheet_en.pdf)) |
| Signalgenerator | Agilent 33220A | im Laborbestand | LAN, USB, GPIB | BNC, 50 Ω, bis 20 MHz. 10 mVpp bis 10 Vpp an 50 Ω, im Leerlauf bis 20 Vpp. Spitze mit Offset höchstens ±10 V im Leerlauf. Kurzschlussfest, schaltet bei Überlast ab. Masse bis 42 V gegen Schutzerde isoliert ([Datenblatt](https://www.farnell.com/datasheets/64291.pdf)) |

Das Oszilloskop hat 4 Kanäle. Jede Prüfspitze bekommt deshalb einen eigenen Kanal. Bei einer Strommessung übernimmt die Leistungszone Kanal 4 oder Kanal 3. Prüfspitze 4 oder 3 ist dann nicht am Oszilloskop.

## Aufbau

![Blockbild](blockbild.png)

Die Relais K1, K2, K4 und K5 liegen in Reihe. Jede Prüfspitze erreicht dadurch zu jedem Zeitpunkt höchstens ein Gerät. Diese Verriegelung gilt auch bei einem Softwarefehler. Ohne Spulenstrom ist jede Prüfspitze von allen Geräten getrennt.

### Signalpfad je Prüfspitze

| Relais | Kontakt NC (Ruhe) | Kontakt NO (aktiv) |
| --- | --- | --- |
| K1 | weiter zu K2 | Oszilloskop, eigener Kanal |
| K2 | weiter zu K4 | Multimeter-Zweig zu K3 |
| K3 | DMM HI | DMM LO |
| K4 | weiter zu K5 | Signalgenerator |
| K5 | offen | Durchgangstest (DIG) |

Zusätzliche Signalrelais:

- **K\_LOGND** verbindet DMM LO mit DUT-GND. Eine Spannungsmessung gegen GND braucht damit nur 1 Prüfspitze. Das gilt auch für den Prototyp mit 1 Probe.
- **K\_SHI und K\_SLO** liegen zwischen K2 und K3 der Prüfspitzen 3 und 4. Sie legen diese Prüfspitzen auf SENSE HI und SENSE LO. Damit ist eine 4-Leiter-Messung mit den Prüfspitzen 1 und 2 als HI und LO möglich.

Für die Prüfspitzen sind das 4 × 5 + 3 = 23 Signalrelais. Dazu kommen 5 Signalrelais für Strommessung und Vorverstärker. Die Platine braucht insgesamt **28 Signalrelais**.

### Leistungszone

Der Stromeingang des Prüflings hat keinen festen Steckertyp. Die Platine nutzt XT30 als eigenen Standard. Je Steckertyp verbindet ein Adapterkabel die Platine mit dem Prüfling. Ein neuer Prüfling braucht deshalb nur ein neues Kabel und keine neue Platine. Der Aufdruck auf dem Kabel nennt Spannung, Strom und Polung.

| Pfad | Eingang | Ausgang | Relais | Sicherung (*Annahme*) | Grenze der Platine |
| --- | --- | --- | --- | --- | --- |
| PSU-A | DP831A CH1 | Stromanschluss „DUT A“ | K\_PSUA | 6,3 A träge | 8 V / 5 A |
| PSU-B | DP831A CH2 | Stromanschluss „DUT B“ | K\_PSUB | 2,5 A träge | 30 V / 2 A |
| LAST | Ausgang des Prüflings | Last DL3021A | K\_LOAD | 8 A | 30 V / 8 A |

Für mehr als 8 A verbindest du die Last direkt mit dem Prüfling. Für den Kurzschlusstest stellt die Software 8 A Konstantstrom ein. Die Funktion SHORT der Last ist verboten, weil die Last bis 40 A zieht. CH3 (−30 V) hat keinen Pfad auf der Platine.

Die Steuerung schaltet zuerst den Ausgang des Netzteils oder der Last per SCPI. Danach schaltet sie das Relais stromlos. Das Relais dient als zweite Trennung und für den Not-Halt.

### Strommessung in der Leistungszone

PSU-A und PSU-B bekommen je einen gleichen Messblock. Er liegt in der Plusleitung, weil GND-Strom auch über USB, Ethernet und die Schirme fließt. Vom Eingang zum Ausgang liegen diese Teile in Reihe:

1. Sicherung, dahinter Überspannungsschutz und Pufferkondensator gegen PGND
2. Relais K\_PSUA oder K\_PSUB
3. Halbleiterschalter. Er schaltet den Prüfling an die laufende Versorgung.
4. Shunt 10 mΩ mit Messverstärker INA240A1. 1 A ergibt 0,2 V am Oszilloskop.
5. Shunt 10 Ω für das Multimeter. Ein Relais überbrückt ihn im Ruhezustand.

**Einschaltstrom:** Das Oszilloskop nimmt die Kurve am 10-mΩ-Shunt auf. Der Bereich reicht bis 24 A, die Bandbreite beträgt 400 kHz.

**Ruhestrom:** Das Multimeter misst die Spannung am 10-Ω-Shunt. Der Bereich reicht bis 20 mA. Die Auflösung beträgt 0,1 µA, die Unsicherheit des Multimeters etwa 0,8 µA. Alle Werte sind berechnet und nicht gemessen.

| Relais | Kontakt NC (Ruhe) | Kontakt NO (aktiv) |
| --- | --- | --- |
| K\_ISCA | Prüfspitze 4 an Oszilloskop Kanal 4 | Strom A an Kanal 4 |
| K\_ISCB | Prüfspitze 3 an Oszilloskop Kanal 3 | Strom B an Kanal 3 |
| K\_DMMSRC | Multimeter an den Prüfspitzen | Multimeter an einem 10-Ω-Shunt |
| K\_IQSEL | Shunt A | Shunt B |
| K\_PRE | Prüfspitze 1 direkt an Kanal 1 | Prüfspitze 1 über den Vorverstärker an Kanal 1 |
| K\_BYPA, K\_BYPB (Leistungsrelais) | 10-Ω-Shunt überbrückt | Strom fließt durch den 10-Ω-Shunt |

K\_DMMSRC trennt HI und LO gleichzeitig von den Prüfspitzen und von K\_LOGND. Das Multimeter liegt deshalb nie zugleich an der Plusleitung und an DUT-GND. Diese Verriegelung gilt auch bei einem Softwarefehler.

## Anforderungen für KiCad

### Elektrik

| ID | Anforderung | Stufe |
| --- | --- | --- |
| E1 | Signalpfad: Auslegung für ±60 V DC und 0,5 A. Betrieb nur bis ±30 V. | MUSS |
| E2 | Alle Signalrelais sind monostabil. Stromlos bedeutet: Prüfspitze getrennt. | MUSS |
| E3 | Der Widerstand vom Probe-Eingang bis zur DMM-Buchse beträgt höchstens 0,5 Ω. | MUSS |
| E4 | Der Weg zum Oszilloskop hat höchstens so viele Relaiskontakte: Prüfspitze 2 hat 1 Kontakt, Prüfspitzen 3 und 4 haben 2, Prüfspitze 1 hat 3. | MUSS |
| E5 | Der zweite Pol von K1 legt den Oszilloskop-Ausgang über 50 Ω auf SGND, solange K1 stromlos ist. | SOLL |
| E6 | Der zweite Pol von K2 und K3 liegt parallel zum ersten. Das senkt den Kontaktwiderstand. | SOLL |
| E7 | DMM HI, LO, SENSE HI und SENSE LO sind potentialfrei. Nur K\_LOGND verbindet LO mit DUT-GND. K\_DMMSRC liegt mit beiden Polen zwischen dem Multimeter und diesem Netz. | MUSS |
| E8 | Der Generator-Eingang hat eine rückstellende Sicherung und einen bidirektionalen Überspannungsschutz mit höchstens 20 pF. Der 33220A liefert bis ±10 V im Leerlauf. Der Schutz sperrt deshalb bis mindestens ±12 V. | MUSS |
| E9 | Jeder Schirm der Signalbuchsen liegt auf SGND. SGND und Logik-GND bilden ein Netz. | MUSS |
| E10 | Eine eigene Klemme „DUT-GND“ liegt auf SGND. Sie führt keinen Versorgungsstrom. | MUSS |
| E11 | Der Leistungs-GND (PGND) ist auf der Platine von SGND getrennt. Ein Lötjumper kann beide verbinden und ist ab Werk offen. Parallel dazu liegen 10 kΩ, damit PGND ohne Prüfling nicht schwebt. Die Verbindung entsteht am Prüfling. | MUSS |
| E12 | Je Leistungspfad: Sicherung, Überspannungsschutz 33 V und LED für den Relaiszustand. Bei PSU-A und PSU-B liegen Überspannungsschutz und LED vor dem Messblock (siehe M3). | MUSS |

### Strommessung

Diese Anforderungen gelten für beide Messblöcke.

| ID | Anforderung | Stufe |
| --- | --- | --- |
| M1 | Shunt 10 mΩ, 1 %, mindestens 2 W, mit 4-Leiter-Anschluss. Messverstärker INA240A1 mit Verstärkung 20 ([Datenblatt](https://www.ti.com/lit/gpn/ina240)). | MUSS |
| M2 | Der Messverstärker liegt vom Netzteil aus vor dem 10-Ω-Shunt. Sein Eingangsstrom verfälscht sonst den Ruhestrom. | MUSS |
| M3 | Hinter dem 10-Ω-Shunt liegt kein Bauteil, das Strom aufnimmt. Das gilt auch für LED, Überspannungsschutz und Spannungsteiler. | MUSS |
| M4 | Shunt 10 Ω, 0,1 %, mindestens 0,5 W. Ein Ruhekontakt überbrückt ihn. Ohne Spulenstrom ist der Shunt überbrückt. | MUSS |
| M5 | Eine Siliziumdiode ab 8 A liegt parallel zum 10-Ω-Shunt. Eine Schottky-Diode ist wegen des Sperrstroms nicht erlaubt. Ab 0,5 A schaltet die Hardware die Überbrückung ohne Firmware ein. | MUSS |
| M6 | Halbleiterschalter: 60 V, höchstens 30 mΩ, Einschaltzeit 10 bis 100 µs über einen Widerstand wählbar (*Annahme*). Er sperrt bei Reset, Not-Halt und Verbindungsabbruch. Der Entwickler prüft den sicheren Arbeitsbereich bei 30 V. | MUSS |
| M7 | Pufferkondensator 1000 µF, 50 V, mit 4,7 kΩ zum Entladen. Rechnung ohne Nachladen: Bei 100 µF am Prüfling sinkt die Spannung um 9 %, bei 470 µF um 32 %. Ein Anschluss für einen zusätzlichen Kondensator ist vorhanden. | MUSS |
| M8 | Der Ausgang des Messverstärkers hat 50 Ω in Reihe und bezieht sich auf SGND. | MUSS |
| M9 | Der Spannungsabfall vom Eingang zum Ausgang beträgt höchstens 1,3 V bei 5 A. Die Software misst die Spannung am Prüfling und stellt das Netzteil nach. | MUSS |
| M10 | Vorverstärker mit Verstärkung 100 für Kanal 1: AC-Kopplung, Bandbreite 1 MHz (*Annahme*). Der Eingang übersteht ±30 V. | SOLL |

### Durchgangstest (DIG)

Der Durchgangstest ersetzt den 5-V-Test. Er dient der schnellen Suche. Den genauen Widerstand misst das Multimeter.

| ID | Anforderung | Stufe |
| --- | --- | --- |
| D1 | Prüfspannung 0,25 V über 100 Ω. Der Strom beträgt höchstens 2,5 mA. Halbleiter leiten bei 0,25 V praktisch nicht. | MUSS |
| D2 | Jede Prüfspitze kann treiben oder mit 100 Ω gegen SGND abschließen. | MUSS |
| D3 | Der ADC misst jede Prüfspitze einzeln. Rechnung: 0 Ω ergibt 125 mV, 10 Ω ergibt 119 mV, 100 Ω ergibt 83 mV. Bei 3,3 V Referenz und 12 Bit entspricht 1 Schritt 0,81 mV. | MUSS |
| D4 | Die Firmware enthält einen einstellbaren Schwellwert. Startwert 20 Ω (*Annahme*). | MUSS |
| D5 | Der Pfad übersteht ±30 V dauerhaft. Der Fehlerstrom bleibt unter 20 mA. | MUSS |
| D6 | Die zweite Prüfspannung 3,3 V über mindestens 1 kΩ ist per Befehl wählbar und nach dem Start aus. | SOLL |

Vorschlag für D5: zwei gegeneinander geschaltete Verarmungs-MOSFETs als Strombegrenzer. Der Entwickler wählt den Typ und prüft ihn in der Simulation.

### Steuerung und Versorgung

| ID | Anforderung | Stufe |
| --- | --- | --- |
| S1 | Ein Raspberry Pi Pico 2 H (RP2350) steuert die Platine. Ein LAN-Modul mit W5500 hängt per SPI daran. Beide stecken auf Buchsenleisten. **ABWEICHUNG** vom ATmega328PB des Originals. Schieberegister schalten die Relais. Ein Baustein 74HCT hebt die Steuersignale von 3,3 V auf 5 V. | SOLL |
| S2 | Der Treiber hat eine integrierte Klemmung gegen Spulenspannung. | MUSS |
| S3 | Ein Pull-up hält den Freigabe-Eingang der Treiber inaktiv. Alle Relais und beide Halbleiterschalter bleiben bei Reset, beim Flashen und ohne Pico aus. | MUSS |
| S4 | Der Mikrocontroller liest die Schieberegister zurück und vergleicht sie mit dem Sollzustand. | MUSS |
| S5 | Bleibt die Verbindung zum Testrechner aus, schaltet die Firmware alle Relais und beide Halbleiterschalter ab. Startwert 10 s (*Annahme*), per Befehl einstellbar. | MUSS |
| S6 | Der Not-Halt unterbricht die 5-V-Versorgung der Spulen in Hardware und sperrt beide Halbleiterschalter. Der Mikrocontroller liest seinen Zustand. | MUSS |
| S7 | Die Steuerung läuft über LAN und ist galvanisch getrennt. Der Schirm der RJ45-Buchse hat keine leitende Verbindung zu SGND. Der Entwickler prüft Übertrager, Schirm, Pinbelegung und Maße am gekauften LAN-Modul, bevor er das Layout zeichnet. USB am Pico dient nur zum Flashen. | MUSS |
| S8 | Versorgung aus dem 24-V-Netzteil über einen isolierten Wandler 24 V auf 5 V, mindestens 10 W, mit Verpolschutz und Sicherung. | MUSS |
| S9 | Anschlüsse: SWD, Reset-Taster, Status-LED, Testpunkte für 5 V, VCOIL, VTEST und SGND. | MUSS |
| S10 | Je Prüfspitze ein 4-poliger Stecker „HEAD“ mit 5 V, Schaltausgang, Reserve und SGND für einen späteren aktiven Probe-Kopf. | SOLL |
| S11 | Die Firmware nimmt Textbefehle über TCP an, 1 Befehl je Zeile, Port 5025 (Annahme). Sie beantwortet \*IDN? wie die anderen Laborgeräte. Nur 1 Verbindung darf schalten. | MUSS |
| S12 | Die Platine hat keine Anmeldung. Sie hängt deshalb nur im Labornetz und ist aus dem Internet nicht erreichbar. Die Firmware nimmt nur eingetragene IP-Adressen an. | MUSS |

Strombedarf an 5 V: Im Betrieb ziehen höchstens 15 Signalrelais und 5 Leistungsrelais zusammen 714 mA. Mit 250 mA für Pico, LAN-Modul und Verstärker (*Annahme*) sind es rund 1,0 A. Sind durch einen Fehler alle Relais aktiv, sind es rund 1,24 A. Der Wandler liefert 2 A.

### Steuerung über das Netzwerk

Die Regel „nur Geräte mit Netzwerkanschluss“ betrifft auch diese Platine. Die erste Fassung des Konzepts sah nur USB vor. **Empfehlung: LAN direkt auf der Platine.**

| Variante | Vorteil | Nachteil |
| --- | --- | --- |
| **LAN-Modul auf der Platine** (Empfehlung) | Jeder Rechner im Labornetz und ein MCP-Server erreichen die Platine direkt. LAN ist schon galvanisch getrennt, USB-UART und digitaler Isolator entfallen. | Pico und LAN-Modul kosten zusammen 17,80 €. Die Firmware entsteht neu. |
| USB am Raspberry Pi 5, ein Dienst stellt die Platine im Netzwerk bereit | Die alte Software passt fast ohne Änderung. | Die Platine hängt am Raspberry Pi 5 und belegt einen USB-Port. Laut Bauteilliste ist im Vollausbau kein Port frei. |

Beide Teile kommen aus Shops, die schon in der Bauteilliste stehen. Die Belegung GPIO16 bis GPIO21 für SPI, Reset und Interrupt folgt dem [W5500-EVB-Pico2](https://docs.wiznet.io/Product/iEthernet/W5500/w5500-evb-pico2) von WIZnet. Dessen Firmware-Beispiele sollten deshalb ohne neue Pinbelegung passen (*Annahme*).

### Layout und Mechanik

| ID | Anforderung | Stufe |
| --- | --- | --- |
| L1 | 4 Lagen, 1,6 mm, durchgehende SGND-Lage unter allen Signalpfaden. | MUSS |
| L2 | Leitungen zu Oszilloskop und Generator haben 50 Ω. Die Leitungen im Pfad Probe zu Oszilloskop sind höchstens 60 mm lang. | SOLL |
| L3 | K1 sitzt direkt an der Probe-Buchse. Der Rest des Baums ist sonst eine offene Stichleitung. | MUSS |
| L4 | Die Leistungszone liegt am Rand, mindestens 3 mm von der Signalzone entfernt. | MUSS |
| L5 | Leiterbahnen der Leistungszone tragen 8 A bei höchstens 20 K Erwärmung. | MUSS |
| L6 | Zielgröße 160 × 100 mm. Das Original misst 104 × 98 mm und ist für 33 Relais zu klein (*Annahme*). Der Halter `signal_multiplexer_holder` (117 × 103 × 45 mm) braucht eine Anpassung: **ABWEICHUNG**. | SOLL |
| L7 | 4 Befestigungslöcher für M3. Das Original hat keine. | MUSS |
| L8 | Alle Buchsen tragen Gerät, Kanal und Grenzwert im Bestückungsdruck. | MUSS |
| L9 | Eingänge der Leistungszone haben XT30-Stecker, Ausgänge haben XT30-Buchsen. Offene Kontakte führen dadurch keine Spannung. Zum Prüfling führen Adapterkabel, je Steckertyp eins. | MUSS |

### Bauteilvorschläge

| Funktion | Bauteil | Menge | Wichtige Daten | Beleg |
| --- | --- | --- | --- | --- |
| Signalrelais | Omron G6K-2F-Y-TR DC5 (LCSC C47190) | 28 | monostabil, 2 Wechsler, 21,1 mA, 60 V DC, 1 A, höchstens 100 mΩ und 3 ms, Mindestlast 10 µA bei 10 mV | [Datenblatt](https://www.farnell.com/datasheets/2914111.pdf), [LCSC](https://www.lcsc.com/product-detail/C47190.html) |
| Leistungsrelais | Omron G5LE-1 DC5 (LCSC C152704) | 5 | 8 A bei 30 V DC, 79,4 mA, höchstens 10 ms. Mindestlast und Ruhekontakt prüfen. | [Datenblatt](https://www.farnell.com/datasheets/2182434.pdf), [LCSC](https://www.lcsc.com/product-detail/C152704.html) |
| Relaistreiber | TI TPIC6B595 (LCSC C7094) | 5 | 40 Ausgänge für 33 Relais und 4 HEAD-Ausgänge, 150 mA, 50-V-Klemmung, 4,5 bis 5,5 V | [Datenblatt](https://www.ti.com/lit/gpn/tpic6b595), [LCSC](https://www.lcsc.com/product-detail/C7094.html) |
| Steuerung mit LAN | Raspberry Pi Pico 2 H und W5500-Modul RBS16003 | 1 | RP2350, LAN 10/100 Mbit/s. 5 V über eine Schottky-Diode an VSYS (1,8 bis 5,5 V). Der Pico versorgt das LAN-Modul mit 3,3 V: typisch 132 mA, erlaubt sind 300 mA | [Pico 2 H](https://www.reichelt.com/de/en/shop/product/raspberry_pi_pico_2_h_rp235x_cortex-m33_microusb-398577), [LAN-Modul](https://www.roboter-bausatz.de/p/w5500-mini-netzwerkmodul-lan-tcp-ip-ethernet), [Datenblatt Pico 2](https://pip-assets.raspberrypi.com/categories/1005-raspberry-pi-pico-2/documents/RP-008299-DS-3-pico-2-datasheet.pdf), [Strom des LAN-Moduls](https://components101.com/modules/w5500-ethernet-module-pinout-datasheet) |
| ADC | Microchip MCP3208 (LCSC C626764) | 1 | 8 Kanäle, 12 Bit, SPI | [LCSC](https://www.lcsc.com/product-detail/C626764.html) |
| Messverstärker | TI INA240A1PWR (LCSC C93965) | 2 | Verstärkung 20, 400 kHz, −4 bis 80 V, Offset höchstens 25 µV | [Datenblatt](https://www.ti.com/lit/gpn/ina240), [LCSC](https://www.lcsc.com/product-detail/C93965.html) |
| Shunt 10 mΩ | Milliohm HoJLR2512-3W-10mR-1% (LCSC C2903468) | 2 | 1 %, 3 W, Bauform 2512 | [LCSC](https://www.lcsc.com/product-detail/C2903468.html) |
| Halbleiterschalter | Typ offen | 2 | siehe M6 | Auswahl offen |
| Wandler 24 V auf 5 V | Traco TEL 10-2411 | 1 | 18 bis 36 V, 5,1 V, 2 A, 1,8 kV Isolation. Bürklin nennt 19 Wochen Lieferzeit des Herstellers. | [Bürklin](https://www.buerklin.com/en/p/traco-power/dc-dc-converters/tel-10-2411/32C4790) |
| XT30 | Amass XT30PW-M (LCSC C431092) und XT30PW-F | je 3 | LCSC nennt 15 A und 20 A, hier höchstens 8 A | [LCSC](https://www.lcsc.com/product-detail/C431092.html) |
| Koaxbuchsen | SMA, Platinenrand | 9 | 4 Prüfspitzen, 4 Oszilloskop, 1 Generator | wie Original |
| Multimeter | Schraubklemme 4-polig oder 4-mm-Buchsen | 1 Satz | HI, LO, SENSE HI, SENSE LO | Auswahl offen |

LCSC hatte am 23.12.2026 nur 9 Stück des G5LE-1 DC5. Für 2 Platinen sind 10 Stück nötig. Den Bestand bei JLCPCB prüft der Entwickler vor der Bestückung.

## Grenzen der Messung

**Das Kabel belastet den Messpunkt.** Laut Bauteilliste sind es 2,1 m im Gerät und 1,9 m bis zum Messgerät, zusammen 4,0 m. *Annahme:* 15 pF Platine, 15 pF Oszilloskop. Bei 97 pF/m ([Datenblatt](https://www.farnell.com/datasheets/4827002.pdf)) ergibt das 418 pF.

| Signal | Rechnung | Bewertung |
| --- | --- | --- |
| I²C, Pull-up 2,2 kΩ | Anstieg 0,85 × R × C = 779 ns | Fast Mode erlaubt 300 ns ([NXP UM10204](https://www.NXP.com/docs/en/user-guide/UM10204.pdf)). Standard Mode mit 1000 ns ist eingehalten. Die Messung kann einen Bus mit 400 kHz stören. |
| I²C, Pull-up 4,7 kΩ | 1665 ns | Auch Standard Mode mit 1000 ns ist überschritten. |
| UART, langsame GPIO | Treiber mit niedrigem Widerstand | unkritisch |
| USB, Ethernet, SD mit hoher Datenrate | 50-Ω-Einzelleitung und 70 MHz reichen nicht | Nicht über diese Platine. Dafür sind Testgeräte am Stecker nötig. |

Maßnahmen in dieser Reihenfolge:

1. Kabel so kurz wie möglich halten. Der Weg der Achsen bestimmt die Länge.
2. Direkt an der Prüfspitze 33 Ω in Reihe vorsehen (*Annahme*). Das dämpft Reflexionen bei schnellen Flanken. Für 4-Leiter-Messungen stört der Widerstand nicht, für 2-Leiter-Messungen zieht die Software ihn ab.
3. Mit der ersten Probe messen, ob I²C mit 100 kHz und mit 400 kHz stabil bleibt.
4. Falls nicht, einen aktiven Probe-Kopf entwickeln. Der Stecker HEAD (S10) ist dafür vorbereitet.

Die 33 Ω brauchen eine kleine eigene Platine an der Prüfspitze. Der Halter braucht wegen der kürzeren Prüfspitzen ohnehin eine Anpassung.

## Ablauf und Sicherheitsregeln

Die Software hält diese Reihenfolge bei jeder Messung ein:

1. Alle Prüfspitzen trennen (`off`).
2. Achsen bewegen und Kontakt herstellen.
3. Mit dem Multimeter die Spannung gegen DUT-GND messen.
4. Freigabe nach dieser Tabelle prüfen.
5. Gerät verbinden, 10 ms warten, messen.
6. Wieder trennen, erst danach die Achsen bewegen.

| Ziel | Freigabe |
| --- | --- |
| Oszilloskop | Spannung höchstens 30 V |
| Widerstand, Diode, Kapazität | Versorgung des Prüflings aus und Spannung unter 50 mV (*Annahme*) |
| Durchgangstest | wie Widerstand |
| Signalgenerator | Spannung unter 0,5 V (*Annahme*) und höchstens 1 Prüfspitze am Generator. Der Generator steht auf „Last hochohmig“, sonst liefert er die doppelte Spannung. Spitze höchstens gleich der Versorgung des Eingangs. |
| Multimeter | höchstens 1 Prüfspitze je Anschluss HI, LO, SENSE HI, SENSE LO |
| K\_LOGND | nur wenn keine Prüfspitze auf LO liegt |

Die Firmware lehnt eine Doppelbelegung von HI, LO, SENSE oder Generator ab. Zwischen Trennen und Verbinden wartet sie mindestens 10 ms.

**Einschaltstrom messen**

1. Netzteil aus, K\_PSUA schließen, K\_ISCA auf Strom schalten.
2. Netzteil einschalten und 1 s warten, bis der Pufferkondensator geladen ist (*Annahme*).
3. Das Oszilloskop wartet auf eine Flanke an Kanal 4.
4. Den Halbleiterschalter einschalten und die Kurve auslesen.

**Ruhestrom messen**

1. Der Prüfling läuft und geht in den Ruhezustand.
2. K\_DMMSRC und K\_IQSEL schalten. Das Multimeter zeigt fast 0 V, weil der Shunt überbrückt ist.
3. Nur weiter, wenn das Netzteil weniger als 20 mA anzeigt. K\_BYPA öffnet die Überbrückung.
4. Spannung messen, durch 10 Ω teilen, danach die Überbrückung zuerst schließen.

Pfad B nutzt K\_PSUB, K\_ISCB, K\_BYPB und Kanal 3.

## Firmware und Software

- Die Firmware vergleicht Befehle exakt. Sie akzeptiert `getSwitchState` und `getSwitchStates` (siehe F2).
- Die alten Befehle `switchA`, `switchB`, `switchDigital`, `pull`, `release` und `test` bleiben als Kompatibilitätsmodus. `pull` nutzt 0,25 V.
- Neue Befehle: `route <1-4> <off|scope|dmmhi|dmmlo|sensehi|senselo|gen|dig>`, `lognd <0|1>`, `power <psua|psub|load> <0|1>`, `switch <a|b> <0|1>`, `current <a|b> <off|scope|dmm>`, `preamp <0|1>`, `measure <1-4>`, `off`, `status`, `id`.
- Jede Antwort endet mit `ok: <Befehl>` oder `error: <Code>`. Alte Befehle behalten ihr altes Antwortformat.
- Die Software spricht Multiplexer und Zielversorgung zurzeit über serielle Geräte an. `usb_signal_multiplexer.py` und `usb_target_power_controller.py` brauchen deshalb eine Variante für TCP. Die Zielversorgung nutzt dann `power` und die SCPI-Steuerung der DP831A.
- Multimeter, Generator, Netzteil und Last brauchen neue SCPI-Treiber in `software/hardware-control/`. Vielleicht ist der Code aus eurem Projekt Ki-Lab nutzbar.

## Abnahme der ersten Platine

| Test | Kriterium |
| --- | --- |
| Einschalten ohne Rechner | Alle Prüfspitzen sind von allen Geräten getrennt, über 100 MΩ. |
| Reset und Flashen | Kein Relais schaltet. |
| Not-Halt | Alle Relais fallen ab und beide Halbleiterschalter sperren, auch wenn die Firmware angehalten ist. |
| Verriegelung | Kein Befehl verbindet 1 Prüfspitze mit 2 Geräten. |
| Pfad zum Multimeter | höchstens 0,5 Ω |
| Durchgangstest | 0 Ω und 10 Ω sind sicher unterscheidbar, eine Siliziumdiode gilt als offen. |
| ±30 V am Eingang DIG | kein Schaden nach 1 min, Strom unter 20 mA |
| Leistungspfad 8 A, 30 min | Erwärmung höchstens 20 K an den Leiterbahnen |
| Oszilloskop-Pfad | −3 dB nicht unter 70 MHz, gemessen mit 50-Ω-Quelle und ohne Probe-Kabel |
| Netzwerkkabel ziehen | Nach 10 s sind alle Relais und beide Halbleiterschalter aus. |
| Strom 1 A und 5 A am 10-mΩ-Shunt | 0,2 V je A, Abweichung höchstens 3 % |
| Ruhestrom 10 µA über einen Widerstand | Abweichung höchstens 1,5 µA |
| Laststufe 2 A bei offener Überbrückung | Die Überbrückung schließt ohne Firmware, der 10-Ω-Shunt bleibt heil. |

## Kosten

**Die erste Bestellung kostet ca. 490 € brutto.** Die Spanne ist 420 bis 590 €. Das ist eine Schätzung ohne Schaltplan und ohne Angebot. Sie enthält 5 Leiterplatten, davon 2 bestückt. Eine der beiden Platinen ist Reserve.

| Position | Betrag | Grundlage |
| --- | --- | --- |
| 5 Leiterplatten, 4 Lagen, 160 × 100 mm | 60 USD | *Annahme* |
| Relais, Treiber, Messverstärker, Shunts, ADC, Schalter, Buchsen für 2 Platinen | 115 USD | LCSC-Preise vom 23.12.2026, Schalter mit Preis eines ähnlichen Typs |
| Übrige Bauteile für 2 Platinen | 60 USD | *Annahme*, 30 USD je Platine |
| Bestückung mit Grundgebühren und Handlöten | 114 USD | [JLCPCB-Preisliste, Standard](https://jlcpcb.com/help/article/pcb-assembly-price), Zahl der Lötstellen geschätzt |
| Versand | 35 USD | *Annahme* |
| **Zwischensumme mit 19 % Einfuhrumsatzsteuer** | **428 €** | 384 USD, Kurs 1,0678 USD je Euro wie im Testkonzept |
| Zollabwicklung des Paketdienstes | 15 € | *Annahme* |
| 1 Pico 2 H, 1 LAN-Modul und 1 Wandler TEL 10-2411 | 45 € | 5,90 € bei Reichelt, 11,90 € bei Roboter-Bausatz, 27,57 € bei Bürklin |
| **Gesamt** | **ca. 490 €** |  |

Nicht enthalten sind Not-Halt-Taster, Adapterkabel, Koaxkabel und Halter. Findet die Abnahme einen Fehler im Layout, kostet eine zweite Fertigung ungefähr noch einmal so viel.

## Folgen für die Bauteilliste

In der Bauteilliste ist nichts geändert. Diese Zeilen sind betroffen:

- „Multiplexerboard (signal-multiplexer, Gerber 1.1)“: Gerber 1.1 nicht bestellen. Für den ProBoter ist die v2 vorgesehen.
- Koaxkabel RG-178: Alle 4 Prüfspitzen brauchen eines. Die Liste rechnet mit 1 Koaxkabel.
- „CF9.05.02“ für GND-, Multimeter- und Power-Probe: Diese festen Rollen entfallen. Auch das USB-Kabel für die Multiplexer-Platine entfällt.
- Neu: Kabel MMCX auf SMA, 5 Kabel SMA auf BNC, Kabel vom Netzteil zur Platine, Adapterkabel zum Prüfling, Netzwerkkabel, Leitungen zum Multimeter, Klemme für DUT-GND, Not-Halt-Taster.

## Offene Punkte

| Nr. | Frage | Wer | Einfluss |
| --- | --- | --- | --- |
| 1 | Erledigt am 23.12.2026: Die v2 entsteht parallel. Das Original von SCHUTZWERK bleibt liegen. | Team | Bestellung |
| 2 | Erledigt am 23.12.2026: Der Signalgenerator ist ein Agilent 33220A. | Team | E8, SCPI-Treiber |
| 3 | Erledigt am 23.12.2026: Die DL3021A mit eingebautem LAN ist zum Kauf vorgesehen. | Team | Pfad LAST |
| 4 | Sind die Ausgänge der DP831A gegen Schutzerde getrennt? Das geprüfte Datenblatt nennt dazu nichts. | Messung im Labor | E11 |
| 5 | Erledigt am 23.12.2026: 2,1 m im Gerät und 1,9 m bis zum Messgerät, laut Bauteilliste. | Team | Kabelkapazität |
| 6 | Welche Relais, MOSFETs und Widerstände hat SCHUTZWERK bestückt? Welche Firmware lief? | SCHUTZWERK | nur für eine Reparatur von Gerber 1.1 |
| 7 | Wie groß sind Eingangskapazität und Einschaltstrom der Prüflinge? | Team | M6, M7 |

## Quellen

Alle Pfade gelten für das Repository [floronics/ProBoter](https://github.com/floronics/ProBoter), Branch `master`, Commit `ba0c0c8`. Die Hardware-Dateien liegen in `hardware/signal-multiplexer/`. Die Datenblätter sind in den Tabellen verlinkt. Die Modelle der Laborgeräte stammen aus unserer internen Geräteliste.
