# 2026-12-24-r05-r11

Accepted 2026-12-24 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `a647fafbca490d41fd8f8d7eed70837c854b78a813022a2d240c3dc0a2f5edf3`
- Accepted board SHA-256: `825e9067e008911bf97fe6c8df20701b325f2ce4f7d3685a3e3fad533cd28f36`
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
| Schematic parity | 32 → 0 deviations |
| Mandatory board checks | serial_mark pass; mounting_holes pass; probe_access pass |
| Capped DRC categories | none; resolved: {} |
| KRT | {"connected": 0, "drc": 0, "stubs-3V3_LAN": 0, "stubs-5V": 0, "stubs-DRV_K506": 0, "stubs-DRV_K801": 0, "stubs-LAN_LAN_RCT": 0, "stubs-LAN_LAN_RXC_N": 0, "stubs-LAN_LAN_RXC_P": 0, "stubs-LAN_LAN_RX_N": 0, "stubs-LAN_LAN_RX_P": 0, "stubs-LAN_LAN_TX_N": 0, "stubs-LAN_LAN_TX_P": 0, "stubs-Lastpfad_LD_F": 0, "stubs-Lastpfad_LD_IN": 0, "stubs-Lastpfad_LD_OUT": 0, "stubs-Leistungspfad_A_PA_12V": 0, "stubs-Leistungspfad_A_PA_S": 0, "stubs-Leistungspfad_B_PB_12V": 0, "stubs-Leistungspfad_B_PB_S": 0, "stubs-Steuerung_VSYS": 0, "stubs-GND": 0, "stubs-Net-_D802-A": 0, "stubs-Net-_D802-K": 0, "stubs-Net-_U1201-EXRES1": 0, "stubs-PGND": 0, "stubs-VCOIL": 0, "cycles-3V3_LAN": 0, "cycles-5V": 0, "cycles-DRV_K506": 0, "cycles-DRV_K801": 0, "cycles-LAN_LAN_RCT": 0, "cycles-LAN_LAN_RXC_N": 0, "cycles-LAN_LAN_RXC_P": 0, "cycles-LAN_LAN_RX_N": 0, "cycles-LAN_LAN_RX_P": 0, "cycles-LAN_LAN_TX_N": 0, "cycles-LAN_LAN_TX_P": 0, "cycles-Lastpfad_LD_F": 0, "cycles-Lastpfad_LD_IN": 0, "cycles-Lastpfad_LD_OUT": 0, "cycles-Leistungspfad_A_PA_12V": 0, "cycles-Leistungspfad_A_PA_S": 0, "cycles-Leistungspfad_B_PB_12V": 0, "cycles-Leistungspfad_B_PB_S": 0, "cycles-Steuerung_VSYS": 0, "cycles-GND": 0, "cycles-Net-_D802-A": 0, "cycles-Net-_D802-K": 0, "cycles-Net-_U1201-EXRES1": 0, "cycles-PGND": 0, "cycles-VCOIL": 0} |
| Renders | render-B_Cu.svg, render-F_Cu.svg, render-In1_Cu.svg, render-In2_Cu.svg |

Verdict of the automatic checks: **review**.

## Review items and advisories

- geometry: {'short_pad_exit': 27, 'pad_exit_off_axis': 17, 'sparse_stitching': 1} (see geometry.json)
- pair reference: coverage or return vias got worse for ['/LAN/LAN_RX_P']
- pair reference: changed high-speed nets with uncovered segments or missing return vias ['/LAN/LAN_RX_N', '/LAN/LAN_RX_P', '/LAN/LAN_TX_N', '/LAN/LAN_TX_P']
- high-speed nets changed: pair geometry, skew and coupling review required for ['/LAN/LAN_RXC_N', '/LAN/LAN_RXC_P', '/LAN/LAN_RX_N', '/LAN/LAN_RX_P', '/LAN/LAN_TX_N', '/LAN/LAN_TX_P']
- power/ground copper changed without a configured current (layout.audits.currents): current and thermal evidence required for ['+3V3_LAN', '+5V', '/Lastpfad/LD_F', '/Lastpfad/LD_IN', '/Lastpfad/LD_OUT', '/Leistungspfad A/PA_12V', '/Leistungspfad A/PA_S', '/Leistungspfad B/PB_12V', '/Leistungspfad B/PB_S', '/Steuerung/VSYS', 'GND', 'PGND', 'VCOIL']
- footprints moved: assembly and access check required
- visual review of the renders required

## Review notes

Befunde R-05 bis R-11 im Entwurf behoben (REVIEW-SCH-02). Geometrie: neue kurze Pad-Anschluesse und ein Hinweis zu Rueckleiter-Vias, kein harter Fehler. LAN_RX_P: Luecke in der Bezugsflaeche 3,81 mm statt 3,86 mm, Ursache unveraendert die Freistellung des Schirmpins 8 (angenommen in REVIEW-FINAL-02 Q1). Laengenunterschied TX 5,7 mm, RX 6,7 mm, bei 100BASE-TX unkritisch. Strom: Lastpfad 8 A hoechstens 6,1 K, PGND-Rueckleiter 2,9 K, alle Pfade hoechstens 7,0 K (pdn.txt). Teile an der LAN-Buchse, am Lastpfad, C1001, C910, R611 und R711 bewegt oder getauscht, Ansichten von L1, L3 und L4 geprueft. Alle sieben Pflichtpruefungen aus pflicht.sh bestanden.

## Reproduction

```json
{}
```
