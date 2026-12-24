# l3-fuellung

Accepted 2026-12-23 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `56e7bf4d02c4ffa5782e6ea0b54888e17d9a7fa87f9258e7cfc00a4ad8674c3f`
- Accepted board SHA-256: `0842e168d7d0b1d463abcab0fdf8386cce70dc8fa43d4ecb6fae9ff5aa57f24c`
- KiCad runtime: 10.0.3
- Techtree commit: `e8523bb482056efe56793fb736cf420d2705d69c`
- Mode / group: group / None

## Checks

| Check | Result |
|---|---|
| Provenance | pass |
| Inventory progress | pass |
| Scope (declared changes only) | pass |
| Native DRC, no new violations | pass; 0 → 0 findings, unconnected 0 → 0 |
| Capped DRC categories | none; resolved: {} |
| KRT | {"connected": 0, "drc": 0, "stubs-GND": 0, "cycles-GND": 0, "stubs-GND24": 0, "cycles-GND24": 0, "stubs-PGND": 0, "cycles-PGND": 0} |
| Renders | render-B_Cu.svg, render-F_Cu.svg, render-In2_Cu.svg |

Verdict of the automatic checks: **review**.

## Review items and advisories

- geometry: {'sparse_stitching': 1} (see geometry.json)
- power/ground copper changed without a configured current (layout.audits.currents): current and thermal evidence required for ['GND', 'GND24', 'PGND']
- visual review of the renders required

## Review notes

Restflaeche auf L3 mit GND, PGND und GND24 gefuellt: Kupferausgleich gegen Verzug, zusaetzlicher Rueckleiter und Waermeverteilung. Leiterbahnen und Vias unveraendert. Alle vier Lagen als Bild angesehen (auch fuer Schritt routing-r9). Stromnachweis PGND/GND24: generator/pdn.py, der Querschnitt wird groesser.

## Reproduction

```json
{}
```
