---
id: TASK-311
title: Reuse the unchanged wiki specification across build tests
status: To Do
assignee: []
created_date: '2026-12-30T16:25:56Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - wiki/test_build.py
  - wiki/build.py
documentation:
  - doc-27
type: enhancement
ordinal: 205000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
WikiTest.setUp loads the full wiki for all 21 tests. The first four Nickel calls per test took 15.97 s in total, including 15.19 s after the first test.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The unchanged wiki baseline loads once when the module runs together.
- [ ] #2 Nested mutations stay local, and edited checkouts still exercise real loading, invalid references and stale bindings.
- [ ] #3 Record before and after evaluator counts, timings, isolation checks and serial suite results in doc-27.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
