---
id: TASK-166
title: Commit the reviewed wiki in every private lab and verify student exports
status: To Do
assignee: []
created_date: '2026-12-24T11:52:11Z'
labels:
  - wiki
dependencies:
  - TASK-106
documentation:
  - doc-2
ordinal: 94000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Extend the pilot to every lab so students can rely on the same lookup location throughout the course.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every private lab contains the full reviewed wiki as ordinary tracked files and links to it from the guide. The all-labs check passes.
- [ ] #2 Release checks detect missing or altered wiki files and broken local links in student exports. A clean export works without a submodule checkout.
- [ ] #3 A documented rehearsal propagates one correction across all labs and verifies that previous releases remain unchanged.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
