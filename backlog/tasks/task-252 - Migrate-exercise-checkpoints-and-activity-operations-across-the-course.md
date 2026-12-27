---
id: TASK-252
title: Migrate exercise checkpoints and activity operations across the course
status: To Do
assignee: []
created_date: '2026-12-27T16:47:53Z'
updated_date: '2026-12-27T16:53:42Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-250
  - TASK-251
references:
  - labs/lab-04/lab/exercises/exercise-03/exercise.ncl
documentation:
  - doc-14
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab 04 route-demo illustrates repeated authoring across activities and assessment. All exercises and shared activity sources need consistent operation semantics.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All draft and implemented checkpoints, including Labs 03, 04 and 07, use doc-14 with stable IDs. Shared lecture and lab activity operations use the new knowledge and competency fields with original teaching roles preserved.
- [ ] #2 Exercise and activity migrations use only surviving source material. No teaching-evidence annotation is copied into operations, objectives or review records.
- [ ] #3 Route-demo covers the original results, repaired bindings, direct poll response, matching event and hypothetical laptop-only failure. Tests allow equivalent solutions and distinguish tool use from assessment.
- [ ] #4 Regenerated lab and course outputs agree with the labs submodule revision.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
