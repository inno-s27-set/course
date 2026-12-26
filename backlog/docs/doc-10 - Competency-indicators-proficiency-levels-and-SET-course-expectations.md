---
id: doc-10
title: Competency indicators, proficiency levels and SET course expectations
created_date: '2026-12-26T10:47:29Z'
labels:
  - curriculum
---
## What should a student be able to do?

A student may interpret a trace independently while still needing help choosing where to look. Describe each capability through observable indicators and judge each indicator separately. A single average would hide which decision the student needs to practise.

## Competency definitions

Keep stable competency IDs, rationale and dependencies in `design/competencies/cmp/*.ncl`. Give each indicator a stable key within its competency, a short action phrase and three observable descriptions of the same action. Specify the circumstances, choices left to the student and evidence of success. Use the following shared meanings.

| Level | Observable performance |
| --- | --- |
| Basic | Performs a familiar task with specified guidance and explains the result. |
| Intermediate | Independently chooses and justifies a method on a changed case. |
| Advanced | Adapts the method to an unfamiliar or ambiguous case and explains its limits. |

Record missing evidence separately. An unobserved student has no established proficiency level. A course requiring no prior proficiency makes a claim about prerequisites, not about a student.

## Worked example

For `CMP:diagnose_discrepancy`, a vote changes but the displayed tally stays the same. A lost write and a counting error both fit. Students may have seen the repair.

| Indicator | Basic | Intermediate | Advanced |
| --- | --- | --- | --- |
| Choose a distinguishing observation | Given a stored vote lookup, predict the old choice for a lost write and the new choice for a counting error. | Choose the lookup independently for a changed vote and justify how the predictions distinguish the causes. | When a read may be stale, design a comparison that rules out stale data and explain what is still uncertain. |
| Explain the mechanism | Trace a supplied faulty operation to the incorrect count. | Use matched observations to explain both the failure and a working comparison. | Predict which further inputs will fail, test a boundary case and explain the limits of the prediction. |

## SET expectations

Keep one record per competency and indicator in `design/curriculum/expectations.ncl`. Generate `expectations.md` for course-wide review and show the same values on competency pages. Preserve the existing Software Project mapping in `design/curriculum/competencies.ncl`.

- **Entry** is the proficiency assumed at course start. Allow an explicit “none required”.
- **Minimum** is the lowest acceptable performance for a mandatory indicator. Allow “no passing minimum” for practice-only indicators.
- **Target** is what regular instruction and practice aim to achieve. It can equal or exceed the minimum.

For example, a course could accept an explanation of a supplied observation while teaching independent selection. If independent selection is essential, set both minimum and target to Intermediate. These examples establish no SET thresholds. Leave unresolved judgments visibly pending. Omit a separate extension field.

## Evidence and review

Plans own practice opportunities. Delivery guidance defines permitted support. Assessment owns evidence requirements, how judgments combine and the consequences for passing. Keep existing pilot rules and proposal status intact. Identify conflicts for review before changing policy.

For each target, cite practice that leaves the relevant decision to the student. For each minimum, cite individual evidence under the required conditions. Record gaps when a task supplies the decision, only team evidence exists or coverage is unknown. A scheduled exercise alone cannot establish attainment.

Use doc-3 for weekly planning and doc-9 for preparation reviews. Share gaps with TASK-126 and TASK-192 where relevant. This model describes intended proficiency and does not introduce student tracking or a numerical grade.
