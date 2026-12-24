# via-c902

Accepted 2026-12-24 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `df4504c5565eb10d6d30ff13d94589e49f842336c1f5992aac3fe5e9e30d3514`
- Accepted board SHA-256: `6ae44d8236e46836370931c9a3cb12b387000c80ba25052100b013f274ad0097`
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
| KRT | {"connected": 0, "drc": 0, "stubs-GND24": 0, "cycles-GND24": 0} |
| Renders | render-B_Cu.svg, render-F_Cu.svg, render-In1_Cu.svg, render-In2_Cu.svg |

Verdict of the automatic checks: **pass**.

## Review items and advisories

- power/ground copper changed without a configured current (layout.audits.currents): current and thermal evidence required for ['GND24']
- visual review of the renders required

## Review notes

Ein Via GND24 an C902 versetzt. Strombelastung GND24 unveraendert (pdn.txt, 0,2 K). Alle Pflichtpruefungen (generator/pflicht.sh) vor der Annahme bestanden.

## Reproduction

```json
{}
```
