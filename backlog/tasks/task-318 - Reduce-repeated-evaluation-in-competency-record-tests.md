---
id: TASK-318
title: Reduce repeated evaluation in competency record tests
status: To Do
assignee: []
created_date: '2026-12-30T19:20:29Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_competency_records.py
documentation:
  - doc-28
  - doc-27
type: enhancement
ordinal: 205000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Competency record tests took 14.96 s. Each method creates a fresh competency tree, including unchanged records.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Record paired evaluator counts and module times in doc-28 showing fewer evaluations of unchanged records.
- [ ] #2 Invalid indicators and changed sources still trigger contract or drift errors, and check mode preserves stale files.
- [ ] #3 An isolated edit cannot affect a subsequent test. Verify affected cases alone and together.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
