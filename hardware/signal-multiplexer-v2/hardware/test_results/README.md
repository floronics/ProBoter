# Laboratory results

This directory contains records of real board tests. Definitions remain in `Teststrategy.md` and `test_strategy/`. Creating a run folder does not mean the test was performed.

Create each run with the skill's `scripts/New-TestRun.ps1`:

```text
<board-revision>/<serial>/<YYYY-MM-DD_run-N>/
  README.md
  measurements.csv
  logs/
  captures/
```

Record the manufactured design revision/commit, assembly/rework variant, serial, firmware/OS, date, operator, environment, equipment/calibration, procedure revision, scope, expected/actual results and deviations. Identify uncommitted source/rework changes by artifact hashes; do not imply a commit fully describes modified hardware.

Existing failed or completed runs are never overwritten or deleted. Link repeat runs and state whether this is an unchanged reproducibility check or a new hypothesis with one deliberately changed variable. Safety aborts require fault investigation before re-energizing. Preserve raw instrument data and final result hashes when closing a run.
