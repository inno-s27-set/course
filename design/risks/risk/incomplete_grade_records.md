---
status: open
iteration: "S27"
owner: "SET course lead"
likelihood: medium
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/incomplete_grade_records.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:incomplete_grade_records · Grade records cannot support either audit

When enrollment, Moodle grades and exam attempts use different identifiers or cutoffs, staff may omit students or combine evidence from incompatible attempts.

## Likelihood

[CON:official_gradebook](../../constraints/con/official_gradebook.md) identifies the official gradebook, but the [export](../../assessment/assessment.md#moodle-grade-export) spans multiple records and has no demonstrated end-to-end reconciliation.

## Impact

A wrong denominator can reverse [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
One confirmed unsupported pass defeats [TOS:supported_passes](../../threshold-of-success/tos/supported_passes.md), while a missing file alone leaves uncertainty.

## Response to test

### Review trigger

Review before adopting the goals, at export and at the grade deadline.
Flag unmatched IDs, duplicate attempts, unresolved grades or missing judgments.

### Prevention

Date roster and withdrawal snapshots, link each pass to its supporting attempt and preserve authorized replacements separately.

### If triggered

Reconcile against originals, isolate unresolved cases and apply the [evidence bounds](../../threshold-of-success/README.md#evaluating-s27).
Report confirmed exceptions separately from unknowns.

### Verification

Use synthetic late entrants, withdrawals, absences, interruptions and repeats.
After service shutdown, reconstruct both verdicts at the grade deadline.
Count only the first valid completed regular sitting or authorized replacement for cohort attainment.
Audit every official pass by the cutoff, including approved repeats and retained judgments.

### Remaining exposure

Correct matching cannot recover evidence that was never collected.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-99.
