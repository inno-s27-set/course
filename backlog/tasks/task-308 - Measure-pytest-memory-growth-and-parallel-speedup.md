---
id: TASK-308
title: Measure pytest memory growth and parallel speedup
status: To Do
assignee: []
created_date: '2026-12-30T14:07:06Z'
updated_date: '2026-12-30T19:20:43Z'
labels:
  - performance
  - testing
dependencies:
  - TASK-305
  - TASK-306
references:
  - pyproject.toml
documentation:
  - doc-26
  - doc-28
type: spike
ordinal: 202000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Serial pytest used about one core and resident memory reached 10.8 GiB. Additional workers could duplicate expensive state or exhaust available memory.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Record serial memory over time and identify the main contributors or document remaining uncertainty.
- [ ] #2 Compare elapsed time, aggregate peak memory and test outcomes for serial and a bounded multiworker run, or document a measured resource limit preventing a safe trial.
- [ ] #3 Record a reproducible worker recommendation in doc-26, including when to stay serial and any isolation failures.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
