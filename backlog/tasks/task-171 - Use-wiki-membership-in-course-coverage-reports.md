---
id: TASK-171
title: Use wiki membership in course coverage reports
status: To Do
assignee: []
created_date: '2026-12-24T16:33:36Z'
labels:
  - wiki
dependencies:
  - TASK-170
references:
  - design/helpers/render_scope.py
documentation:
  - doc-7
ordinal: 99000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The course currently reads Members lists from design guides. Moving these lists into the wiki must preserve the meaning of the teaching evidence.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Course authors can reference wiki topics and examples through the design registry. Invalid references fail validation.
- [ ] #2 Coverage uses Nickel membership without reading design topic Markdown. Existing shared members remain traceable and intentional mapping differences are documented.
- [ ] #3 Before and after reports and regression tests show that membership and example links alone add no teaching minutes, practice or assessment.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
