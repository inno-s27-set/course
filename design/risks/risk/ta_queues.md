---
status: open
iteration: "S27"
owner: "Lab instructor"
likelihood: high
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/ta_queues.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:ta_queues · TA queues displace checks and help

When scheduled visits coincide with technical problems, one TA may miss timely requests and carry unfinished work into later sessions.

## Likelihood

[CON:group_staffing](../../constraints/con/group_staffing.md) gives one TA for 25 students.
The [workload study](../../studies/ta-workload/README.md) identifies competing demands but supplies no observed wait times.

## Impact

A student waiting for technical help may lose the chance to practise the independent investigation required by [TOS:cohort_attainment](../../threshold-of-success/tos/cohort_attainment.md).
Repeated waits cut into [CON:investigation_time](../../constraints/con/investigation_time.md) and unresolved checks may delay a lab pass or consume defense time.

## Response to test

### Review trigger

Review during labs 2–9 and weekly marking.
Flag unserved requests at departure or quiz processing that consumes the next support period.

### Prevention

Compare the current two periods with the three-period proposal, stagger visits and budget quiz entry separately.

### If triggered

Log timely requests, schedule make-ups outside defense slots and reduce peak visits or request cover.

### Verification

Measure actual waits, missed visits and retries in a busy group and time entry and verification for 25 papers separately.

### Remaining exposure

Shared TA assignments under [ASM:group_schedule](../../assumptions/asm/group_schedule.md) can remove apparent spare time.

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-25 for scheduling, TASK-93 for observed waits and TASK-94 for quiz processing.
