---
id: TASK-304.10
title: Show first tool exposure, practice and reuse across weeks
status: To Do
assignee: []
created_date: '2026-12-30T12:49:58Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.1
references:
  - design/curriculum/tools.md
  - design/helpers/render/render_tools.py
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/tests/test_tools.py
  - TASK-192
  - TASK-221
documentation:
  - doc-25
  - doc-23
  - doc-24
parent_task_id: TASK-304
type: enhancement
ordinal: 191000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A tool can be installed for an activity, demonstrated by staff or operated by a student. Counting all three as student practice hides weeks that introduce too many interfaces and overstates what students have done. Keep the existing derivation from exact competency levels.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 design/views/tools.md shows first recorded exposure, confirmed new interfaces when earlier coverage is complete, reuse, practice and checks by week. Identify concentrated introductions, conditional use and tools with no later mapped use, with links to the underlying operations.
- [ ] #2 Derive tool claims from the roles and exact levels in doc-23. Keep setup, staff provisioning, demonstrations, tool-free performance, unknown mappings and student operation distinguishable. Avoid adding a second authored list of tools to operations.
- [ ] #3 Tests cover conditional Docker use, the distinction between pgAdmin and psql and interpretation of supplied rows. Reconcile weekly counts and occurrences with the existing tool report and explain any changed classification.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
