---
id: TASK-284
title: Derive lab identities and introduce each lab to students
status: To Do
assignee: []
created_date: '2026-12-29T11:28:03Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/labs/lab.ncl
documentation:
  - doc-21
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors repeat lab numbers in IDs and headings. The purpose line often repeats the exercise list without explaining why the work matters. Use Lab 03 in doc-21 as the example.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All ten labs derive identity from their directory without authored IDs and retain stable scoped references in schedules, standalone validation and pinned checkouts.
- [ ] #2 Both root views show Lab NN and a shared intro that establishes context without revealing the solution. Authored overview titles and purposes are retired.
- [ ] #3 Explicit EX-NN imports use unquoted keys. Generated pages preserve exercise order, setup, evidence, closing instructions, draft warnings and TA privacy.
- [ ] #4 Tests cover invalid lab identities, stable references, page regeneration and release boundaries. Authoring examples reflect the new fields.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
