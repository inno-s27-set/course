---
id: TASK-109
title: Validate lecture and lab activities in weekly plans
status: To Do
assignee: []
created_date: '2026-12-21T15:35:53Z'
labels:
  - curriculum
dependencies:
  - TASK-108
references:
  - design/helpers/plans.py
documentation:
  - doc-3
ordinal: 70000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lecture summaries and lab prose cannot reliably identify who operates a tool, what help students receive or which observation they produce. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A detailed plan can record timed demonstrations, student work, support, decisions, results, item roles and tool choices while summary plans still load.
- [ ] #2 Validation checks references, teaching order, role consistency and separate time budgets without double-counting shared work.
- [ ] #3 Generated instructor guides and tests cover standalone activities, split exercises, no-operation reasoning and omitted versus empty records.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
