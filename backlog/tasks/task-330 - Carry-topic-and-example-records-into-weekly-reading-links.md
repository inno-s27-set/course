---
id: TASK-330
title: Carry topic and example records into weekly reading links
status: To Do
assignee: []
created_date: '2026-12-31T14:17:34Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - design/plans/plan.ncl
documentation:
  - doc-30
ordinal: 165000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The optional readings array requires strings and render_scope.py looks up each referenced wiki entry again. Preserve the information needed for a link without exporting a whole article.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Plans accept canonical topic and worked example records and reject unknown targets and other kinds.
- [ ] #2 Tests cover absent readings, nested topic paths and example links with unchanged titles, order and destinations. Public exports contain no embedded articles or private fields.
- [ ] #3 The readings example in design/helpers/README.md uses records.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
