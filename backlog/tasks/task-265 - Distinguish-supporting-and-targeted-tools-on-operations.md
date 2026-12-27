---
id: TASK-265
title: Distinguish supporting and targeted tools on operations
status: To Do
assignee: []
created_date: '2026-12-27T22:37:24Z'
labels:
  - curriculum
  - design
dependencies: []
references:
  - design/contracts.ncl
  - design/helpers/course_coverage.py
documentation:
  - doc-17
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Flat operation lists cannot tell a Docker availability probe from intentional Nix practice. Give authors one classification that preserves tool inventories and lets coverage follow the teaching or check context.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Nickel and helper validation accept tools.supporting and tools.targeted on activity and check operations and reject unknown, repeated or overlapping tool references.
- [ ] #2 Consumers can enumerate the union without changing unrelated tool lists. Existing course and assessment inputs remain readable during migration without duplicate credit.
- [ ] #3 Tests cover staff demonstrations, assumptions, guided and independent practice and checks. Supporting tools never earn practice or assessment credit.
- [ ] #4 Derived events retain operation identity, guidance and available tool-specific scope, performance, support and source. Authoring guidance explains both roles.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
