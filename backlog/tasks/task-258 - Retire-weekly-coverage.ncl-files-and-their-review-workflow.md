---
id: TASK-258
title: Retire weekly coverage.ncl files and their review workflow
status: To Do
assignee: []
created_date: '2026-12-27T20:49:28Z'
labels:
  - curriculum
dependencies:
  - TASK-257
references:
  - design/curriculum/reviews/README.md
documentation:
  - doc-15
ordinal: 168000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The eleven manually maintained reviews can drift from the activities they describe. Removing them must preserve useful findings and avoid treating incomplete evidence as complete.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All eleven weekly coverage.ncl files, imports and obsolete review dependencies are gone. No replacement weekly inventory is required. Unrelated lecture helpers remain intact.
- [ ] #2 Account for scoped assumptions and observations, and retain unresolved actionable findings in linked Backlog work, reusing TASK-192 where applicable.
- [ ] #3 Instructor coverage and student revision regenerate from current sources with private evidence protected. Tests show missing materials cannot silently produce confirmed gaps or readiness.
- [ ] #4 Update author guidance, generated links and fixtures. Verify all plans, affected reports, regression tests and links.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
