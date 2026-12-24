# Funktionsprüfung der schnellen Schnittstellen

| Schnittstelle | Aufbau | Kriterium |
|---|---|---|
| Ethernet 100BASE-TX (W5500) | 3 m Cat5e an einen Switch im Labornetz, Echo-Test über TCP Port 5025 mit 1000-Byte-Paketen | Verbindung mit 100 MBit/s Vollduplex, 1 h ohne Abbruch und ohne falsche Daten |
| SPI0 zum W5500 | Takt 20 MHz, Versionsregister 100 000-mal lesen | immer 0x04 |
| 50-Ω-Pfad Prüfspitze zu Oszilloskop | Generator oder Netzwerkanalysator mit 50 Ω, Abschluss 50 Ω am Ausgang | −3 dB nicht unter 70 MHz, Rückflussdämpfung nur zur Information |

Diese Prüfungen ersetzen keine Konformitätsmessung (Augendiagramm, Impedanz, EMV). Die Ethernet-Leitungspaare haben keine Testpunkte.
