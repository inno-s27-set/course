---
status: open
iteration: "S27"
owner: "Exam coordinator"
likelihood: high
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/investigation_timeout.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:investigation_timeout · Lab 10 ends before students can submit

The retained quiz and supervised deadline may leave too little time for setup, investigation, writing and receipt, especially during interruptions.

## Likelihood

[CON:exam_timetable](../../constraints/con/exam_timetable.md) leaves 165 minutes and the [timing plan](../../assessment/exam.md#lab-10) uses the entire window.
Beginner speed under [ASM:prior_tool_experience](../../assumptions/asm/prior_tool_experience.md) is unknown.

## Impact

An unfinished attempt can prevent a valid demonstration for [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
Early defenses can divert the only supervisor under [CON:group_staffing](../../constraints/con/group_staffing.md).

## Response to test

### Review trigger

Review during the pilot and each sitting.
Flag any missing receipt 165 minutes after quiz collection, delayed technical help or omitted comparison.

### Prevention

Rehearse a short report and protected submission time with no early defenses as the baseline.

### If triggered

Stop early defenses, log interruptions and seek authorized replacement sittings.
Revisit quiz placement if only 180 minutes works.

### Verification

Compare matched fresh cases with and without the quiz and record times by phase, incomplete work, help waits and recovery after a machine failure.

### Remaining exposure

A shorter report may omit evidence needed for grading.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-95.
