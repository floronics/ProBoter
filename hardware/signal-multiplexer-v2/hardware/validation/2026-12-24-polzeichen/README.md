# polzeichen

Accepted 2026-12-24 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `7b797cc1e9c433b2a34ae11ca5deeb06dc7574198317ce9c10a4ac33476013cc`
- Accepted board SHA-256: `46fd42847ef996472133e02f482c9f92dd22e5337530b0fee9437d4c6ffbcc93`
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
| KRT | skipped |
| Renders | none |

Verdict of the automatic checks: **pass**.

## Review items and advisories

- visual review of the renders required

## Review notes

F-44: Polzeichen an J802 waagrecht, 1,5 mm hoch, Strich 0,2 mm. Nur zwei Texte im Bestueckungsdruck geaendert, Kupfer und Fuellung unveraendert. Bild angesehen: beide Zeichen lesbar neben dem richtigen Pol, frei von Pads und Nachbartexten. Alle 8 Pflichtpruefungen bestanden.

## Reproduction

```json
{}
```

## Weitere Nachweise für diese Platine

| Datei | Inhalt | Ergebnis |
|---|---|---|
| `fertigungspruefung/` | Manifest mit Seriennummer, Bohrungen, Messzugang, Paargeometrie und Leitungsgeometrie (`generator/manifest.py`) | alle bestanden |
| `via_in_paste.json`, `silk_plot.json` | Vias in Lötpaste, Druck auf Lötstopp-Öffnungen | bestanden |
| `fabrication.json` | Vergleich der Fertigungsdateien mit der Platine | „fail" nur wegen 75 Drehkorrekturen ohne `jlc_rotations.json`, die Quellen stehen in `fertigung/drehkorrekturen.csv` |

Strom, Erwärmung, Bezugsflächen, Bauteiltemperatur und ERC sind nicht neu gerechnet. Kupfer, Bauteile und Schaltplan sind gleich, es gelten die Nachweise aus [rxc-abstand](../2026-12-24-rxc-abstand/README.md).

Gemessen im Gerber-Druck: „−" an J802 ist 1,34 mm breit und 0,20 mm hoch, Mitte bei (123,5 / 134,7). „+" ist 1,34 × 1,34 mm groß, Mitte bei (123,5 / 127,5).
