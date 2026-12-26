---
status: open
iteration: "S27"
owner: "Lab infrastructure lead"
likelihood: medium
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/concurrent_downloads.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:concurrent_downloads · Concurrent downloads delay a whole group

When fresh forks require the same uncached inputs, simultaneous requests may stall and displace practice across a group.

## Likelihood

[PP:setup_delays](../../pain-points/pp/setup_delays.md) reports delays, but the [Nix concern](../../pain-points/README.md#risk-review) documents no throttling or confirmed dependency.

## Impact

One shared bottleneck could take minutes from all 25 investigations under [CON:investigation_time](../../constraints/con/investigation_time.md) and reduce preparation for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).

## Response to test

### Review trigger

Review before lab 1 and at each fresh start through lab 9.
Check request logs for throttling or retries that consume investigation time.

### Prevention

Inventory actual downloads, pin inputs and prefetch large shared dependencies before the session.

### If triggered

Switch to a tested local copy or prepared VM and reschedule displaced practice if neither works.

### Verification

Start 25 cold clients together, force a cache miss and time recovery.
Check whether recovery preserves the full 100 minutes in labs 2–9.
Compare first and later starts, counting students who never start as having zero practice minutes.

### Remaining exposure

A warm rehearsal can hide upstream changes and overlapping groups under [ASM:group_schedule](../../assumptions/asm/group_schedule.md).

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-90.
