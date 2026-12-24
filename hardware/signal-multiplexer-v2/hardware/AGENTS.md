# Project instructions for Claude Code

- Use the installed skill `kicad-design-techtree` as the binding router and phase-gate contract for hardware and KiCad work. Read only the specialist sections named in its specialist cards.
- Read `README.md` first, then `design/techtree-plan.md`: it holds the permissions, phase status, decisions (`REVIEW-<TOPIC>-NN`) and the next step. Replace status there; do not append chronicles.
- Functional groups live in `design-blocks.json`. Place group-wise and route in stages (high-speed, signals, power, test points, GND), each first within groups and then between groups. Query `layout_inventory.py`, kicad-happy summaries and `context.py` instead of loading raw analysis files.
- Use JLCPCB exclusively for component procurement, PCB fabrication and assembly, including prototypes. DigiKey/Mouser only for datasheet and material data.
- No board is fabricated without a JLCPCB serial number: placeholder square on the silkscreen (`check_serial_mark.py` passed) and the matching order option. No waiver; only the user can change this rule.
- Every screw hole is a plated pad on GND, and nothing but ground copper lies under the screw head (ISO head diameter for the hole; `check_mounting_holes.py` passed). No waiver; only the user can change this rule.
- All planned measurements are taken from one board side (probe side). Add a test point there instead of turning the board; a measurement with the board turned needs a recorded reason and acceptance by the user (`check_probe_access.py`).
- Run the techtree preflight with the phase profile before each phase. Do not bypass missing or incompatible prerequisites.
- The main agent runs on Opus and is the only writer of design files. Important decisions go to a Fable subagent with a decision packet in `design/decisions/`.
- Git: work on `claude/<phase>` branches of the revision branch `rev-<X>`. Never push to `main` without the user's explicit permission; every push to `main` is a versioned release.
- Keep the test strategy in `Teststrategy.md`, definitions in `test_strategy/`, real results in `test_results/` and product qualification results in `produktakte/`.
- On Windows call KiCad through the techtree's `Invoke-KiCadQuiet.ps1`.
