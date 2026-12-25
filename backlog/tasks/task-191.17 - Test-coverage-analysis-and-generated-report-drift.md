---
id: TASK-191.17
title: Test coverage analysis and generated report drift
status: To Do
assignee: []
created_date: '2026-12-25T09:02:34Z'
labels:
  - curriculum
dependencies:
  - TASK-191.15
  - TASK-191.16
references:
  - design/checks.md
documentation:
  - doc-9
parent_task_id: TASK-191
ordinal: 136000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Incomplete mappings and ambiguous order can produce misleading results.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Fixtures exercise transitive paths, cycles, differing uses of one tool, entry evidence, reading and lab timing, uncertain order and incomplete reviews
- [ ] #2 Both outputs have repeatable drift checks and documented validation commands
- [ ] #3 Curriculum findings remain advisory and separate from structural failures
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
