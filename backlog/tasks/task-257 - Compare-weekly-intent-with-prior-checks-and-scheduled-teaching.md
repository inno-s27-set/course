---
id: TASK-257
title: Compare weekly intent with prior checks and scheduled teaching
status: To Do
assignee: []
created_date: '2026-12-27T20:49:17Z'
labels:
  - curriculum
dependencies:
  - TASK-256
references:
  - design/helpers/course_coverage.py
documentation:
  - doc-15
ordinal: 167000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A reviewer needs to see what students must bring, what earlier checks could establish and where teaching diverges from weekly intent. TASK-192 owns the investigation of individual assessment paths.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Derive requirements and prior introductions, practice and checks from scheduled operations and prerequisites. Distinguish earlier weeks from preparation within the week and exclude self or later evidence.
- [ ] #2 Weekly views compare expected outcomes with introductions, practice and checks by source in both directions. Each finding links to the relevant material.
- [ ] #3 Preserve exact actions, indicator levels, scope, guidance, timing and planned versus authored evidence. Show unsupported demands and unknowns separately. Neither assumptions nor checks imply attainment.
- [ ] #4 Regression tests cover removing practice while retaining a target, a harder check, guided versus independent work, a later quiz and incomplete mappings.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
