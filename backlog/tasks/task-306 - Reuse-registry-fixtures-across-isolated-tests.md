---
id: TASK-306
title: Reuse registry fixtures across isolated tests
status: To Do
assignee: []
created_date: '2026-12-30T14:06:52Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_registry.py
documentation:
  - doc-26
type: enhancement
ordinal: 200000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The registry module took 53 seconds. Each of its 14 tests copies inputs and generates a registry, including cases that only read it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Measure setup separately and demonstrate fewer repeated generations and a lower median module runtime.
- [ ] #2 Edited inputs remain isolated and generation, drift and invalid binding checks still exercise the intended behavior.
- [ ] #3 Registry tests pass alone and in the full root suite with before and after timings recorded.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
