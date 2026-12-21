# Exercises

Check each exercise’s [capabilities](../capabilities/README.md) against [Lecture Polls](../software/sw/SW-001.md) and the [course lab environment](../software/sw/SW-002.md).
These exercises await a runnable build and a rehearsal on the student setup.

- [EX-001 · Diagnose a lost vote and verify the repair](ex/EX-001.md)
- [EX-002 · Diagnose an unreachable staging endpoint](ex/EX-002.md)
- [EX-003 · Correlate a changed vote with a handler event](ex/EX-003.md)
- [EX-004 · Compare a passing run with a running build](ex/EX-004.md)
- [EX-005 · Locate a wrong choice in the voting rule](ex/EX-005.md)
- [EX-006 · Explain both counts from stored choices](ex/EX-006.md)
- [EX-007 · Compare the vote exchange with the results page](ex/EX-007.md)
- [EX-008 · Verify who can close a poll](ex/EX-008.md)
- [EX-009 · Compare two checks for an ignored change](ex/EX-009.md)
- [EX-010 · Locate the first wrong result on a request path](ex/EX-010.md)
- [EX-011 · Judge a results latency claim](ex/EX-011.md)

## Adding records

Assign the next unused number for exercises. Keep IDs through renames and scheduling changes and never recycle retired numbers.
Link new exercises here.

Create `ex/EX-NNN.md` for a student task with a distinct goal and observable result.
Link at least one operation and any relevant concepts and principles.
Use **Assume** for prerequisites and **Practise** for items students develop in the exercise.
Link required capabilities and explain how applicable [constraints](../constraints/README.md) affect the task.

Link the exercise from the **Exercises** section of each relevant [problem record](../problems/README.md).
Describe the question it helps answer there.

## Scheduling and review

In a [weekly plan](../plans/PLAN-003/plan.toml), set `exercise = "EX-001"` on each relevant activity.
Omit the field for standalone activities.
Review the [weekly variant](../software/README.md) against the capabilities of every exercise included in the lab. Keep outcomes, timing, support and teaching roles in the plan.
An exercise can await scheduling. Its item lists never add teaching coverage.

To review a gap, find the capability ID in `ex/`, then the exercise ID in the plans.
Follow each matching activity's `outcomes` in the same plan and review the corresponding checks.

### Review a persistence gap

In [EX-001](ex/EX-001.md), students need to [retrieve the same record](../capabilities/cap/CAP-001.md) before and after each intervention.
Check the [storage variant](../software/sv/SV-003.md) for that lookup and the [lab environment](../software/sw/SW-002.md) for [controlled container replacement](../capabilities/cap/CAP-003.md).

Suppose students can restart the database but cannot replace its container.
In the [instructor guide](../plans/PLAN-003/README.md#instructor-guide), find the activities that address W3-02.
A restart can preserve the record even with a broken mount, so repeating it after the patch cannot verify the repair.

To keep W3-02, provide an environment where students can replace the container.
Otherwise revise the outcome and its [assessment](../plans/PLAN-003/README.md#assessment-coverage) to reflect what students can demonstrate.
