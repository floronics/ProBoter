# Ansichten mux-v2 Rev. A

Stand 24.12.2026, Platine sha256 `46fd4284…`. Nur zum Ansehen, maßgeblich sind die KiCad-Dateien.

| Datei | Inhalt |
|---|---|
| [mux-v2_schraeg.png](mux-v2_schraeg.png), [mux-v2_oben.png](mux-v2_oben.png), [mux-v2_unten.png](mux-v2_unten.png) | 3D-Ansichten |
| [mux-v2_bestueckungszeichnung.pdf](mux-v2_bestueckungszeichnung.pdf) | Bestückungszeichnung aus dem Fertigungsentwurf |
| [../validation/mux-v2-schaltplan.pdf](../validation/mux-v2-schaltplan.pdf) | Schaltplan, 13 Seiten |

26 Teile haben in KiCad kein 3D-Modell und fehlen in den Bildern: SMA-Buchsen, LAN-Buchse, K801, U901, J601, J701, J801, J603, J703, die Sicherungen, SW1001 und die Buchsenleisten für den Pico. Sie sind eingeplant und stehen in der Stückliste.

Neu erzeugen: `kicad-cli pcb render` für die Bilder, `generator/fertigung.py` für die Zeichnung. Nach jeder Änderung der Platine ersetzen.
