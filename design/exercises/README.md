# Exercises

Check each exercise’s [capabilities](../capabilities/README.md) against the application and environment in the [weekly variant](../software-variants/README.md).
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
- [EX-012 · Separate a poll filter fault from a tally fault](ex/EX-012.md)

## Adding records

Assign the next unused number for exercises. Keep IDs through renames and scheduling changes and never recycle retired numbers.
Link new exercises here.

Create `ex/EX-NNN.md` for a student task with a distinct goal and observable result.
Use the following headings for the parts that should survive a change of week, tool or fixture.

| Section | What to record |
| --- | --- |
| Starting situation | What students encounter and what they can observe initially. |
| Goal | The question to resolve or behavior to achieve. |
| Decisions | Which observations to select, what to predict and what conclusions to draw. |
| Observable result | What students can show and explain to justify their answer. |
| Assume | Prerequisites students already need when they start. |
| Practise | Actions and reasoning students develop during the work. |
| Required capabilities | Link each capability and say what the application or environment must let students do or observe. |
| Constraints | Link applicable [course limits](../constraints/README.md) and explain how they shape the task. |
| Changed case | Vary a relevant condition and say what students must reconsider. |

Across **Assume** and **Practise**, link at least one [operation](../operations/README.md) and any relevant concepts and principles.
Check that each operation’s observable result matches the student action.
Keep the same ID if another tool or fixture still lets students answer the same question and demonstrate the result.

Link the exercise from the **Exercises** section of each relevant [problem record](../problems/README.md).
Describe the question it helps answer there.

## Scheduling and review

In the weekly plan, link each activity to at most one exercise. Omit `exercise` for standalone work, including demonstrations.
Record minutes, outcomes and teaching roles there. Use the activity’s task and support text to specify the prompt, expected evidence, supplied choices and decisions left to students.

Start a new activity when students face a different decision, receive different support, move to a different working state or must produce different evidence.
Keep steps together when they serve one decision under the same conditions.

> **Example — Lecture Polls.**
> In [Week 3](../plans/plan/PLAN-003/plan.toml), both `compare` and `repair` use `exercise = "EX-001"`.
> Students first explain a loss with the original mount, then verify a fresh write with the corrected mount.
> Supplying the replacement command leaves students free to choose how to prove replacement.
> Telling them to compare container IDs supplies that choice too, as the comparison activity does.

> **Example — Lecture Polls.**
> For [EX-006](ex/EX-006.md), a query template with blank filters leaves students to choose the poll and voter.
> A query filled in for the reported vote lets students demonstrate execution and explain the rows.
> That run alone cannot show they selected the right evidence independently.

Review the [weekly variant](../software-variants/README.md) against the capabilities of every exercise included in the lab.
An exercise can await scheduling. Its item lists never add teaching coverage.

To review a gap, find the capability ID in `ex/`, then the exercise ID in the plans.
Follow each matching activity's `outcomes` in the same plan and review the corresponding checks.

### Review a persistence gap

In [EX-001](ex/EX-001.md), students need to [retrieve the same record](../capabilities/cap/CAP-001.md) before and after each intervention.
Check the [storage variant](../software-variants/sv/SV-003.md) for both that lookup and [controlled container replacement](../capabilities/cap/CAP-003.md).

Suppose students can restart the database but cannot replace its container.
In the [instructor guide](../plans/plan/PLAN-003/README.md#instructor-guide), find the activities that address W3-02.
A restart can preserve the record even with a broken mount, so repeating it after the patch cannot verify the repair.

To keep W3-02, provide an environment where students can replace the container.
Otherwise revise the outcome and its [assessment](../plans/plan/PLAN-003/README.md#assessment-coverage) to reflect what students can demonstrate.
