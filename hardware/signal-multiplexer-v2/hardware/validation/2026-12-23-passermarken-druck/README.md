# passermarken-druck

Accepted 2026-12-23 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `0842e168d7d0b1d463abcab0fdf8386cce70dc8fa43d4ecb6fae9ff5aa57f24c`
- Accepted board SHA-256: `458daf343b7d079c5685a363a17e8883d55014fdda9003c4aee36398656b38c8`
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
| KRT | {"connected": 0, "drc": 0, "stubs-GND": 0, "cycles-GND": 0, "stubs-PGND": 0, "cycles-PGND": 0} |
| Renders | render-B_Cu.svg, render-F_Cu.svg, render-In2_Cu.svg |

Verdict of the automatic checks: **review**.

## Review items and advisories

- geometry: {'sparse_stitching': 1} (see geometry.json)
- power/ground copper changed without a configured current (layout.audits.currents): current and thermal evidence required for ['GND', 'PGND']
- footprints moved: assembly and access check required
- visual review of the renders required

## Review notes

Drei Passermarken, nummerierte Pinlisten HEAD, Polaritaet und Grenzwert ZUSATZ-C, PGND auf L3 mit 3 mm Abstand zur GND-Leitung nach H3. Ansichten geprueft, Stromnachweis und Lagenpruefung neu gerechnet (validation/2026-12-23-review). 23 fremde Flaechen nur neu gefuellt, Umriss gleich; KUEHL_DMM_HI_P_B2 verliert 10,6 mm2 Randstreifen durch geaenderte Zonenreihenfolge, Kuehlkupfer je Paar weiter 7,6 bis 9,5 cm2 (Soll 6).

## Reproduction

```json
{}
```
