# Beschaffungsprüfung, 23.12.2026

- **Umfang:** 114 Positionen mit 368 Teilen. Alle Positionen sind bei JLCPCB gelistet, 70 davon als Extended.
- **Werkzeug:** `python -X utf8 generator/sourcing.py <components.sqlite> bestand.csv`. Ergebnis je Position: [bestand.csv](bestand.csv).
- **Bestand:** Katalog-Abzug vom 26.10.2026. Zehn knappe Positionen zusätzlich live bei LCSC abgefragt. Knappste Position ist BSP149 mit 340 Stück, das reicht für 42 Platinen.
- **Grenze:** Der Bestand für die Bestückung stammt aus dem Abzug, nicht aus einer Live-Abfrage. Vor der Bestellung ist er im Warenkorb erneut zu prüfen.

| Kritische Position | Bestand JLC / LCSC live | Zweitquelle bei JLCPCB | Bemerkung |
|---|---|---|---|
| BSP149H6327 (C534558) | 340 / 674 | BSP129H6327 (C79340), 629 Stück, SOT-223 | BSP129 hat einen höheren R_DS(on), Ersatz nur nach Prüfung |
| URB2405YMD-20WR3 (C7461411) | 385 / 540 | keine mit gleicher Bauform | Risiko: nur eine Quelle |
| RF1334-000 (C207187) | 994 / 3980 | keine mit gleicher MPN | PTC 1812, 0,14 A, 60 V |
| IRFS7537TRLPBF (C538034) | 1502 / 116 | keine mit gleicher MPN im D2PAK | Risiko: nur eine Quelle |
| INA240A1PWR (C93965) | 2253 / 1468 | INA240A1QPWRQ1 (C553123), 230 Stück | gleiche Anschlüsse |
| MCP3208T-CI/SL (C626764) | 1137 / 771 | MCP3208-CI/SL (C16939), 593 Stück | gleiches Teil, andere Verpackung |
| G5LE-14 5VDC (C116963) | 1565 / 0 | JQC-3FF/005-1ZS (C9221), 5759 Stück | Ersatz nur nach Prüfung von Anschlussbild und Kontaktdaten |
| G6K-2F-Y-TR DC5 (C47190) | 70834 / 3077 | G6K-2F-Y DC5 (C231389), 5231 Stück | gleiches Teil, andere Verpackung |
| TPIC6B595DWR (C7094) | 6171 / 1499 | keine mit gleicher MPN | |
| 0452012.MRL (C151123) | 5397 / 3680 | keine mit gleicher MPN | |

**Abweichung bei der Bezeichnung:** C116963 heißt im Katalog „G5LE-14 5VDC", im Schaltplan „G5LE-14 DC5". Es ist dasselbe Relais mit 5-V-Spule.
