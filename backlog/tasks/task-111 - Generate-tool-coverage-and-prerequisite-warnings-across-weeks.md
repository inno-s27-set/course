---
id: TASK-111
title: Generate tool coverage and prerequisite warnings across weeks
status: To Do
assignee: []
created_date: '2026-12-21T15:35:55Z'
labels:
  - curriculum
dependencies:
  - TASK-109
references:
  - design/helpers/render_tools.py
documentation:
  - doc-3
ordinal: 72000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The tool report selects only the count pilot. Staff need to see where each interface is taught, assumed or checked and where the record is incomplete. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 tools.md includes every week and links positive entries to their lecture, activity or check with guidance and assessment type.
- [ ] #2 Staff infrastructure, mention, demonstration, practice, assumed use and tested use remain distinct. Unknown history never proves a first use.
- [ ] #3 Tests cover missing choices, invalid mappings, recurrence across gaps, early assumptions, checks without prior practice and weekly introduction counts.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
