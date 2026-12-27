---
id: doc-12
title: SET knowledge expectations and outcome reviews from planned coverage
created_date: '2026-12-27T10:20:54Z'
updated_date: '2026-12-27T10:21:50Z'
labels:
  - curriculum
---
## What should an outcome tell us?

An instructor should be able to ask what SET expects students to know about a named volume, where they practise that reasoning and which part a particular question can reveal. Removing an exercise should expose a gap if the expectation still stands. Adding a harder question should expose an additional demand without raising the expectation.

This proposal keeps the direct links introduced by TASK-239. It replaces the earlier suggestion in doc-11 that checks reference composite outcomes. Use doc-9 for preparation before use and doc-10 for proficiency by competency indicator.

## What to author and what to derive

| Source | Responsibility |
| --- | --- |
| Wiki | Define each concept, principle and tool once. Topic membership and reading links carry no SET expectations. |
| SET curriculum | Choose the intended performance for a concept or principle by its canonical wiki ID. Start with the expectations instructors can justify. |
| Competency indicator | Keep the existing entry, minimum and target decisions and the evidence for each proficiency level. |
| Lecture or lab operation | Record what students must already know, what instruction introduces and what students practise. Give each referenced item its own performance and role. |
| Check | Identify only the knowledge and indicator levels the prompt can reveal with the permitted help. Keep its evidence and limits. |
| Outcome review | For the selected scope, join authored expectations with all mapped occurrences. Link each observation to its source. |

The outcome needs no separate narrative, ID or link from a check. Generate the wording from the term or indicator, the expected performance and the source actions. Keep criteria that depend on a specific case with its exercise or prompt.

An expectation can be undecided, deliberately excluded as a target, or set to one or more explicit performances. A missing decision stays undecided. Preserve an explicit exclusion so repeated reviews distinguish a settled scope choice from an omission. No complete list of wiki terms is needed before the first review.

## Proposed vocabulary for the pilot

Use the same four actions for concepts and principles. Classify what the student has to contribute given the supplied information. A task can require different actions for different items.

| Action | What the student contributes | Example |
| --- | --- | --- |
| Recognize | Select or identify something from supplied alternatives or an example. | Point out the named volume in a supplied mount list. |
| Recall | Retrieve a fact or rule without seeing the answer. | State what happens to the writable layer on restart. |
| Explain | Give a reason, distinction or relationship in their own words. | Explain why a successful restart leaves the storage location uncertain. |
| Apply | Use knowledge to reach a conclusion in a concrete case. | Predict which vote remains visible when the replacement mounts a different volume. |

Record each action the prompt actually elicits. A correct prediction using a printed rule leaves unaided recall open. Asking for a prediction and a reason can sample both application and explanation. Keep guidance, permitted references and whether the case changed visible alongside the action. Following a supplied procedure alone gives no evidence of the reasoning behind it. Track tools through operations and retain Basic, Intermediate and Advanced for competency indicators.

The existing preparation review uses `recognize`, `explain`, `procedure`, `apply`, `changed-case` and `unknown` in `design/curriculum/coverage.ncl`. Preserve the meaning of those records. Record an unresolved action when the source cannot support a classification. In particular, a changed case can still be guided.

## Worked example

In Week 3, suppose SET expects students to explain when a replacement can reuse mounted data. The storage exercise asks them to switch from the original volume to an empty one and back. The proposed `mount-demo` asks them to predict what they will see at the same destination, inspect the mount and explain the result. Staff supply the inspection command.

| Item | What the prompt can reveal |
| --- | --- |
| Named volume | Whether the student can explain the difference between source and destination in this case. |
| A replacement can reuse mounted data | Whether the student can apply the principle to another volume and explain the prediction. |
| Diagnose a discrepancy, explain the mechanism | Basic with guidance, as mapped by the checkpoint. |

The review should show the additional application demand alongside the explanation target. The prompt leaves unaided recall, bind mounts, independent probe selection and deletion of the original volume unresolved. The expectation here illustrates the comparison and awaits a curriculum decision.

## Reading mismatches

Include both expected items with no occurrences and occurrences with no expectation. Show requirements, introductions, practice and checks separately, retaining every action, support level and source. Weekly learning summaries use scheduled student practice. A course target need not be practised every week.

| Finding | Decision for the course team |
| --- | --- |
| Target lacks matching practice or a check | Inspect the available evidence and decide whether more practice or a check is warranted. Some targets need no individual assessment. |
| Practice extends beyond the target | Keep useful enrichment, trim the exercise or explicitly extend the expectation. |
| A check demands additional reasoning or less help | Review fairness, earlier preparation and the stated scope before using the check. |
| An item is required before suitable preparation | Inspect the entry assumption and earlier teaching using doc-9. |
| A mapped item has no decision | Adopt an expectation, record an intentional exclusion or leave it open. |

Compare exact performances first. Preserve both an unmatched expectation and additional coverage when the performances differ. A single highest value could hide a missing action. Flag incomplete mappings as unknown and qualify claims of absence by review scope. The plan records opportunities. Individual attainment requires student responses and evidence of help received. This review changes no grades or passing criteria.

## Pilot and revision

Use Weeks 3, 4 and 7 to test the vocabulary against storage, networking and database work. Compare following the supplied loopback request with explaining the failed connection. Compare predicting a new tally with adapting a query that assumes knowledge of a composite key. Record ambiguous cases and the evidence needed to classify them consistently.

Review findings with the course team. Extend authored expectations deliberately as the team resolves mismatches. Keep unresolved instances visible for the next review. Share relevant findings with TASK-192 on preparation and TASK-221 on proficiency evidence.

## Related work

| Task | Deliverable |
| --- | --- |
| TASK-240 | Define SET knowledge expectations for concepts and principles |
| TASK-241 | Record knowledge demands on individual operations and checks |
| TASK-242 | Compare authored expectations with planned knowledge and competency coverage |
| TASK-243 | Pilot knowledge expectations and coverage in Weeks 3, 4 and 7 |
