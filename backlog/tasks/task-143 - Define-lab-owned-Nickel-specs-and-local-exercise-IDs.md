---
id: TASK-143
title: Define lab-owned Nickel specs and local exercise IDs
status: To Do
assignee: []
created_date: '2026-12-22T21:50:10Z'
updated_date: '2026-12-22T21:56:07Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-142
references:
  - design/exercises/exercise.ncl
  - labs/README.md
documentation:
  - doc-6
ordinal: 100000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The global exercise catalog and weekly plan currently split ownership of a lab schedule and the exercises it runs. Independent lab authors need a contract they can validate alongside their software.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A lab fixture imports shared course contracts and declares its environment, time budget, investigations, standalone activities and ordered exercise allocations in lab/lab.ncl.
- [ ] #2 Each exercise.ncl supports student instructions, required curriculum items, local outcomes, teaching roles, activity estimates, support, capabilities and instructor evidence.
- [ ] #3 Tests accept EX-03 in two labs, resolve LAB-07/EX-03/predict across repositories and reject duplicate local IDs, missing references and invalid budgets. Reordering preserves identity.
- [ ] #4 The lab stack and activity operation_tools reference the same TOOL registry. A fixture lists FastAPI and PostgreSQL in the stack, identifies psql for querying and keeps exercise knowledge requirements separate.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
