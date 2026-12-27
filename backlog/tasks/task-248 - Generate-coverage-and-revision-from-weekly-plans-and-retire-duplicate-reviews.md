---
id: TASK-248
title: Generate coverage and revision from weekly plans and retire duplicate reviews
status: To Do
assignee: []
created_date: '2026-12-27T13:35:31Z'
labels:
  - curriculum
dependencies:
  - TASK-246
  - TASK-247
documentation:
  - doc-13
ordinal: 158000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the evidence has authoritative owners, both reports can follow the weekly plan imports and shared records. The current fallback for missing reviews would otherwise conceal omissions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Both renderers work without curriculum/reviews/PLAN-*.ncl. A regression test changes one teaching source and verifies both applicable outputs without double counting.
- [ ] #2 Compare all eleven weeks against the baseline and explain every changed finding, limit or revision prompt. Generated source links resolve to the new owners.
- [ ] #3 Remove the eleven coverage files, obsolete loading logic and stale guidance. Preserve unrelated readiness reviews and notes.
- [ ] #4 Regenerate both reports and pass the coverage tests, both renderer --check commands and link checks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
