---
id: doc-10
title: Competency indicators, proficiency levels and SET course expectations
created_date: '2026-12-26T10:47:29Z'
updated_date: '2026-12-26T12:00:04Z'
labels:
  - curriculum
---
## What should a student be able to do?

A student may interpret a trace independently while still needing help choosing where to look. Describe each capability through observable indicators and judge each indicator separately. A single average would hide which decision the student needs to practise.

## Competency definitions

Keep stable competency IDs, rationale and dependencies in `design/competencies/cmp/*.ncl`. Use `description` to summarize the capability. Assign proficiency only to individual indicators. When migrating a record, replace `expected_performance` and `observable_evidence` together with `description` and `indicators`.

Give each indicator a stable local `key` and a short `action`. Describe the same action in `levels.basic`, `levels.intermediate` and `levels.advanced`. Each level has two fields.

- `performance` states the conditions, what the prompt supplies and what the student must decide or explain.
- `evidence` names the work an instructor can inspect to judge that performance.

| Level | Observable performance |
| --- | --- |
| Basic | Performs a familiar task with specified guidance and explains the result. |
| Intermediate | Independently chooses and justifies a method on a changed case. |
| Advanced | Adapts the method to an unfamiliar or ambiguous case and explains its limits. |

Record missing evidence separately. An unobserved student has no established proficiency level. A course requiring no prior proficiency makes a claim about prerequisites, not about a student.

## Worked example

For `CMP:diagnose_discrepancy`, a vote changes but the displayed tally stays the same. A lost write and a counting error both fit. Students may have seen the repair.

For the indicator `choose_observation`, the decision about where to inspect the update changes with the level.

| Level | Performance | Evidence |
| --- | --- | --- |
| Basic | Given a stored vote lookup, predict its result for each cause and explain the difference. | The old choice for a lost write and the new choice for a counting error, with a reason for each prediction. |
| Intermediate | On a changed case, independently choose where to inspect the update, justify the predictions and compare them with the result. | The chosen inspection point, two distinct predictions and the observed value that favors one cause. |
| Advanced | When a read may be stale, design a comparison that checks freshness and explain what remains uncertain. | The freshness check, its results and the causes still consistent with them. |

A correct answer to a supplied lookup demonstrates interpretation. To assess independent selection, leave the inspection point open.

## SET expectations

Record proposed `expectations` inside each indicator in its competency record. Generate `design/curriculum/expectations.md` and the competency pages from those same values. Preserve the existing Software Project mapping in `design/curriculum/competencies.ncl`.

- **Entry** is the proficiency assumed at course start. Allow an explicit “none required”.
- **Minimum** is the lowest acceptable performance for a mandatory indicator. Allow “no passing minimum” for practice-only indicators.
- **Target** is what regular instruction and practice aim to achieve. It can equal or exceed the minimum.

For example, a course could accept an explanation of a supplied observation while teaching independent selection. If independent selection is essential, set both minimum and target to Intermediate. See `design/curriculum/expectations.md` for current proposals. Assessment policy determines passing requirements. Leave unresolved judgments visibly pending. Omit a separate extension field.

## Evidence and review

Plans own practice opportunities. Delivery guidance defines permitted support. Assessment owns evidence requirements, how judgments combine and the consequences for passing. Keep existing pilot rules and proposal status intact. Identify conflicts for review before changing policy.

For each target, cite practice that leaves the relevant decision to the student. For each minimum, cite individual evidence under the required conditions. Record gaps when a task supplies the decision, only team evidence exists or coverage is unknown. A scheduled exercise alone cannot establish attainment.

Use doc-3 for weekly planning and doc-9 for preparation reviews. Share gaps with TASK-126 and TASK-192 where relevant. This model describes intended proficiency and does not introduce student tracking or a numerical grade.
