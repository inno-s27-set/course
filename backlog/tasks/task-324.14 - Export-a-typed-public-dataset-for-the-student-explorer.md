---
id: TASK-324.14
title: Export a typed public dataset for the student explorer
status: To Do
assignee: []
created_date: '2026-12-30T21:52:02Z'
labels:
  - students
  - student-views
  - explorer
dependencies:
  - TASK-324.11
  - TASK-324.12
references:
  - design/helpers/export_explorer.py
  - design/helpers/explorer/contract.py
  - design/helpers/explorer/dataset.ts
  - design/helpers/tests
  - TASK-304.11
documentation:
  - doc-29
parent_task_id: TASK-324
type: enhancement
ordinal: 196000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The existing instructor snapshot includes curriculum review details and source links. Student searches need the same course facts as the Markdown views with a smaller, explicitly reviewed set of fields and public destinations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A versioned student export with checked TypeScript types reuses existing evidence and identities for weeks, topics, terms, skills, tools, practice, revision and public resources. Changing a shared record updates the corresponding Markdown and export consistently.
- [ ] #2 Export validation covers stable identifiers, resolvable relationships, partial records, safe destinations and deterministic regeneration. Browser code does not recalculate teaching, assessment or preparation judgments.
- [ ] #3 Tests inject private quiz and TA text, personal data and private links and confirm their absence from the exported payload. Existing instructor export checks still pass.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
