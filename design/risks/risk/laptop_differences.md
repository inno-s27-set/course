---
status: open
iteration: "S27"
owner: "Lab infrastructure lead"
likelihood: high
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/laptop_differences.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:laptop_differences · Laptop differences consume investigation time

With different host runtimes and file systems, a working lab may fail or run slowly on some laptops, leaving students unable to finish verification.

## Likelihood

[PP:setup_delays](../../pain-points/pp/setup_delays.md), [PP:node_requires_nix](../../pain-points/pp/node_requires_nix.md) and [PP:wsl_performance](../../pain-points/pp/wsl_performance.md) describe multiple setup problems.
Neither Node.js nor WSL is established as the cause in S27.

## Impact

Repeated losses on the machines in [CON:personal_laptops](../../constraints/con/personal_laptops.md) can remove whole practice opportunities under [CON:investigation_time](../../constraints/con/investigation_time.md) and threaten [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).

## Response to test

### Review trigger

Review during setup and labs 2–9.
Flag a failed smoke test or a start, reset or interruption that leaves less than 100 investigation minutes.

### Prevention

Use the planned lab 1 recovery time to test a short launch path and a documented reset on each supported system.

### If triggered

Move affected students to a verified environment and arrange replacement practice for missed steps.

### Verification

Time first and repeated runs on Windows with WSL, Linux and macOS.
Compare usable minutes and unfinished cases by configuration, including non-starters.

### Remaining exposure

The setup allowance cannot absorb every later fork or hardware difference.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-90.
