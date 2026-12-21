---
id: TASK-105
title: Pin the public wiki as an instructor course submodule
status: To Do
assignee: []
created_date: '2026-12-21T15:20:38Z'
labels: []
dependencies:
  - TASK-104
references:
  - .gitmodules
  - design/delivery/reference.md
documentation:
  - doc-2
ordinal: 66000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to reproduce the documentation reviewed with a course revision while the public wiki continues to evolve.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The course tracks inno-s27-set/wiki at wiki/ via public HTTPS.
- [ ] #2 A fresh clone can initialize only the wiki at the recorded commit without private credentials.
- [ ] #3 Instructor instructions cover contributing changes and advancing the pin. An older course checkout still resolves its original wiki revision after an update.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
