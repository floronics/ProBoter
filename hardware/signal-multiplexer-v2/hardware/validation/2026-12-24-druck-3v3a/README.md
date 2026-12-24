# druck-3v3a

Accepted 2026-12-24 into `mux-v2.kicad_pcb`. Status: accepted.

## Provenance

- Baseline SHA-256: `fe37f3d4e2f2b19701149799cd11502fb0c530a8c1b074e4dc34bd384be79bec`
- Accepted board SHA-256: `a647fafbca490d41fd8f8d7eed70837c854b78a813022a2d240c3dc0a2f5edf3`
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

Nur Bestueckungsdruck und Schriftfeld (F-30, F-35, F-36): sechs Texte versetzt, Revision A. Ober- und Unterseite im Bild angesehen. Kupferfuellung unveraendert. schematic_parity_after 199 ist die bekannte Kopie ohne Schaltplan; DRC mit Schaltplan meldet 0.

## Reproduction

```json
{}
```
