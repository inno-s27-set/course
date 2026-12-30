---
id: TASK-312
title: Reuse generated Lab 7 pages across isolated test checkouts
status: To Do
assignee: []
created_date: '2026-12-30T16:25:57Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_labs.py
  - design/helpers/render/render_lab_readmes.py
documentation:
  - doc-27
type: enhancement
ordinal: 206000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
LabTests.setUp rewrites imports and generates the same pages for 28 tests. The first lab and two exercise evaluations per test consumed 12.03 s together. Separate rendering of the ten private labs checks a different behavior.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Initial fixture generation runs once across the lab class and each test gets independent writable files with working imports.
- [ ] #2 Source edits, swapped imports, drift, release privacy and isolated private lab rendering retain their existing checks.
- [ ] #3 Record before and after evaluator counts, timings, isolation checks and serial suite results in doc-27.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
