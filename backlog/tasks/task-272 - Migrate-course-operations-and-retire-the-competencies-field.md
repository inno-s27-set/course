---
id: TASK-272
title: Migrate course operations and retire the competencies field
status: To Do
assignee: []
created_date: '2026-12-28T11:28:28Z'
updated_date: '2026-12-28T12:47:53Z'
labels: []
dependencies:
  - TASK-271
  - TASK-274
references:
  - design/model.md
  - labs/lab-07/lab/exercises/exercise-01/exercise.ncl
documentation:
  - doc-19
ordinal: 167000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Migrate lectures, labs and checks to the three contracts in DOC-19 after the authoring rules and validators are ready. Preserve prerequisite-only actions and distinguish instructor exposure from student performance. Keep unrelated competency catalogues and references intact.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All authored sources, fixtures and examples use Demonstration for instructor modelling, LearningOperation for student activity and AssessmentOperation for checks. Include Lab 7 start-and-launch as a worked example.
- [ ] #2 Every operation declares requires. Supporting learning actions such as locate-handler explicitly declare practises = [] and retain their position, demands and tools. Validators reject omitted relationships and empty demonstration or assessment targets.
- [ ] #3 Review Lecture 3 trace-writes, knowledge-only and tool-only actions, and all quiz solutions. Preserve broad evidence where appropriate and add reviewed missing competency levels only for genuine performance objectives.
- [ ] #4 Compare prerequisites, introductions, practice, assessment, knowledge actions, tools and guidance by operation and exact level before and after migration. Document and review evidence changes and regrouping.
- [ ] #5 Legacy competencies on operations fails validation. Course validation, report generation, drift checks and relevant tests pass with current author guidance.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Refresh the baseline after TASK-274 and verify it against the initial inventory.
2. Migrate sources and fixtures using DOC-19 and the authoring reference. Review evidence differences.
3. Remove legacy paths, regenerate affected reports and run course and test checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Baseline from load_plans across 11 weeks contains 171 distinct steps. Exact level targets exist on 15 lecture steps, 44 lab steps and 19 lab solutions. The remaining 13 lecture steps, 27 lab steps, 8 lab solutions and 45 quiz solutions include entire activities and checks with no level evidence. Regrouping alone cannot cover these. Lecture 7 join-accounts introduces a whole competency. Lab 7 locate-handler requires locate-code at its original position. Keep these separate from exact levels. Lab 7 supplies a reset and a manual page/log check, with no required automated smoke test.

Returned to To Do pending TASK-273 and TASK-274. Explicitly empty practice is intentional for supporting student actions. No fourth operation type is planned.
<!-- SECTION:NOTES:END -->
