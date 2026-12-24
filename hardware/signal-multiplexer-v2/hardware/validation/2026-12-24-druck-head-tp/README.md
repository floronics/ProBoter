# druck-head-tp

Accepted 2026-12-24 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `6ae44d8236e46836370931c9a3cb12b387000c80ba25052100b013f274ad0097`
- Accepted board SHA-256: `fe37f3d4e2f2b19701149799cd11502fb0c530a8c1b074e4dc34bd384be79bec`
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
| KRT | skipped |
| Renders | none |

Verdict of the automatic checks: **pass**.

## Review items and advisories

- visual review of the renders required

## Review notes

Nur Bestueckungsdruck (F-25, F-26, F-27). Oberseite in 9 Ausschnitten und Unterseite aus dem Plot angesehen: Legenden frei, Polzeichen vollstaendig, Seriennummernfeld frei. Kupfer, Stopp, Paste, Umriss und Bohrdaten im Gerber identisch zur geprueften Platine 6ae44d82. schematic_parity_after 199 entsteht, weil die Kopie keinen Schaltplan enthaelt; DRC mit Schaltplan meldet 0.

## Reproduction

```json
{}
```
