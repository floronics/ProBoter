# review1-korrektur

Accepted 2026-12-24 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `458daf343b7d079c5685a363a17e8883d55014fdda9003c4aee36398656b38c8`
- Accepted board SHA-256: `df4504c5565eb10d6d30ff13d94589e49f842336c1f5992aac3fe5e9e30d3514`
- KiCad runtime: 10.0.3
- Techtree commit: `e8523bb482056efe56793fb736cf420d2705d69c`
- Mode / group: group / None

## Checks

| Check | Result |
|---|---|
| Provenance | pass |
| Inventory progress | pass |
| Scope (declared changes only) | pass |
| Native DRC, no new violations | pass; 106 → 0 findings, unconnected 0 → 0 |
| Capped DRC categories | none; resolved: {} |
| KRT | {"connected": 0, "drc": 0, "stubs-BYP_EN_A": 0, "cycles-BYP_EN_A": 0, "stubs-BYP_EN_B": 0, "cycles-BYP_EN_B": 0, "stubs-LAN_LAN_TCT": 0, "cycles-LAN_LAN_TCT": 0, "stubs-Leistungspfad_A_PA_M": 0, "cycles-Leistungspfad_A_PA_M": 0, "stubs-Leistungspfad_A_PA_OUT": 0, "cycles-Leistungspfad_A_PA_OUT": 0, "stubs-Leistungspfad_B_PB_M": 0, "cycles-Leistungspfad_B_PB_M": 0, "stubs-Leistungspfad_B_PB_OUT": 0, "cycles-Leistungspfad_B_PB_OUT": 0, "stubs-Steuerung_BYP_RD_A": 0, "cycles-Steuerung_BYP_RD_A": 0, "stubs-Steuerung_BYP_RD_B": 0, "cycles-Steuerung_BYP_RD_B": 0, "stubs-GND": 0, "cycles-GND": 0, "stubs-GND24": 0, "cycles-GND24": 0, "stubs-Net-_J1201-Pad11": 0, "cycles-Net-_J1201-Pad11": 0, "stubs-PGND": 0, "cycles-PGND": 0, "stubs-SHIELD_LAN": 0, "cycles-SHIELD_LAN": 0} |
| Renders | render-B_Cu.svg, render-F_Cu.svg, render-In1_Cu.svg, render-In2_Cu.svg |

Verdict of the automatic checks: **review**.

## Review items and advisories

- geometry: {'short_pad_exit': 6, 'pad_exit_off_axis': 1, 'sparse_stitching': 1} (see geometry.json)
- pair reference: coverage or return vias got worse for ['/LAN/LAN_RX_P']
- power/ground copper changed without a configured current (layout.audits.currents): current and thermal evidence required for ['/Leistungspfad A/PA_M', '/Leistungspfad A/PA_OUT', '/Leistungspfad B/PB_M', '/Leistungspfad B/PB_OUT', 'GND', 'GND24', 'PGND', 'SHIELD_LAN']
- footprints moved: assembly and access check required
- visual review of the renders required

## Review notes

Korrekturen nach Fable-Review Runde 1. Bilder der geaenderten Stellen geprueft (Buchse J1201, Seriennummernfeld, 10-Ohm-Shunts, Bestueckungsdruck). geometry: 6 kurze Pad-Abgaenge an 0603 und Flaechenanschluessen, unkritisch. pair_reference: LAN_RX_P laeuft 2,6 mm ueber den Freiraum des Schirmpins 8 auf In1, Folge von F-04, bei 100BASE-TX elektrisch kurz, zur Bewertung an Fable. Stromnachweis PA/PB unveraendert (pdn.txt).

## Reproduction

```json
{}
```
