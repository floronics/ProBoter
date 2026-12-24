# rxc-abstand

Accepted 2026-12-24 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `825e9067e008911bf97fe6c8df20701b325f2ce4f7d3685a3e3fad533cd28f36`
- Accepted board SHA-256: `7b797cc1e9c433b2a34ae11ca5deeb06dc7574198317ce9c10a4ac33476013cc`
- KiCad runtime: 10.0.3
- Techtree commit: `8bd25e9e3efb8ce6ba68ec1cdc79aa9125942cc5`
- Mode / group: group / None

## Checks

| Check | Result |
|---|---|
| Provenance | pass |
| Inventory progress | pass |
| Scope (declared changes only) | pass |
| Native DRC, no new violations | pass; 0 → 0 findings, unconnected 0 → 0 |
| Schematic parity | 0 → 0 deviations |
| Mandatory board checks | serial_mark pass; mounting_holes pass; probe_access pass |
| Capped DRC categories | none; resolved: {} |
| KRT | {"connected": 0, "drc": 0, "stubs-3V3_LAN": 0, "stubs-LAN_LAN_RXC_P": 0, "stubs-GND": 0, "cycles-3V3_LAN": 0, "cycles-LAN_LAN_RXC_P": 0, "cycles-GND": 0} |
| Renders | render-F_Cu.svg |

Verdict of the automatic checks: **review**.

## Review items and advisories

- geometry: {'short_pad_exit': 1, 'sparse_stitching': 1} (see geometry.json)
- high-speed nets changed: pair geometry, skew and coupling review required for ['/LAN/LAN_RXC_P']; reference audit passed
- power/ground copper changed without a configured current (layout.audits.currents): current and thermal evidence required for ['+3V3_LAN', 'GND']
- footprints moved: assembly and access check required
- visual review of the renders required

## Review notes

Paar LAN_RXC: check_pair_geometry.py meldete 0,79 mm Kopplung mit 0,56 mm Abstand. C1206 0,06 mm nach links, LAN_RXC_P neu gefuehrt, GND_F neu gefuellt, alle anderen Flaechen unveraendert. Bild der LAN-Ecke angesehen. Stromrechnung in 47 Faellen gleich, hoechstens 7,0 K. Neuer Hinweis short_pad_exit an C1206 Pad 1 (0,06 mm, +3V3_LAN) hingenommen: kurzes Leitungsende an einem Kondensator.

## Reproduction

```json
{}
```

## Weitere Nachweise für diese Platine

| Datei | Inhalt | Ergebnis |
|---|---|---|
| `fertigungspruefung/` | Manifest mit Seriennummer, Bohrungen, Messzugang, Paargeometrie und Leitungsgeometrie (`generator/manifest.py`) | alle bestanden |
| `pdn.txt` | Strom und Erwärmung, 47 Fälle (`generator/pdn.py`) | höchstens 7,0 K, alle Widerstände wie vor der Korrektur |
| `geometry_check.json` | Bezugsflächen, Rückleiter-Vias, Randabstand | nur LAN_RXC_P ist 0,05 mm kürzer, sonst wie vorher |
| `thermal_estimate.json` | Temperatur der Bauteile bei 40 °C | alle unter der Grenze |
| `via_in_paste.json`, `silk_plot.json` | Vias in Lötpaste, Druck auf Lötstopp-Öffnungen | bestanden |
| `erc.json` | ERC des Schaltplans | 0 Fehler, 4 erklärte Warnungen |
| `fabrication.json` | Vergleich der Fertigungsdateien mit der Platine | „fail" nur wegen 75 Drehkorrekturen ohne `jlc_rotations.json`, die Quellen stehen in `fertigung/drehkorrekturen.csv` |
