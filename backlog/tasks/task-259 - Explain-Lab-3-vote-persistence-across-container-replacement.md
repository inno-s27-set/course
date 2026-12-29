---
id: TASK-259
title: Explain Lab 3 vote persistence across container replacement
status: To Do
assignee: []
created_date: '2026-12-27T21:31:53Z'
updated_date: '2026-12-29T12:06:35Z'
labels:
  - curriculum
  - labs
dependencies: []
references:
  - labs/lab-03/lab/lab.ncl
  - design/plans/plan/PLAN-03/plan.ncl
  - labs/lab-03/lab/exercises/exercise-04/exercise.ncl
documentation:
  - doc-16
  - doc-3
ordinal: 154000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A vote can disappear after replacement even when a restart appears safe. Students need to isolate storage lifetime before operating the full stack.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Reproduce the loss and recovery of a keyed vote with disposable storage and a named volume. Preserve evidence before reset.
- [ ] #2 The plan, exercises, software brief and generated reviews reflect the existing time budget and distinguish local from staging evidence.
- [ ] #3 Students use a supplied comparison procedure to relate image, container logs and mounts to the observed result.
- [ ] #4 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
From TASK-285, implement the missing executable keyed lookup and define exit codes, a failure control and the replacement command. Rehearse container and mount checks as a student. Record platform, revision, observations and time separately for laptop and staging.
<!-- SECTION:NOTES:END -->
