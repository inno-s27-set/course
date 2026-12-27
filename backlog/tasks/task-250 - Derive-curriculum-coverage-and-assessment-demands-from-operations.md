---
id: TASK-250
title: Derive curriculum coverage and assessment demands from operations
status: To Do
assignee: []
created_date: '2026-12-27T16:47:49Z'
updated_date: '2026-12-27T16:53:40Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-249
references:
  - design/helpers/course_coverage.py
documentation:
  - doc-14
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The knowledge index and Python reports read flat links and explicit annotations. Migrated sources need traceable coverage without parallel authoring or inflated counts.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Nickel indexes and Python validation, coverage and progression expose operation-specific actions, indicator levels, source, guidance, timing and role with stable check rollups.
- [ ] #2 Tests distinguish assumptions, introductions, practice, assessment and incidental tool use. Alternative solution steps do not become mandatory grading or entry prerequisites.
- [ ] #3 Remove all teaching-evidence readers and fallback logic. Tests derive coverage solely from remaining sources and accept gaps from deleted annotations without reconstruction or parity checks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
