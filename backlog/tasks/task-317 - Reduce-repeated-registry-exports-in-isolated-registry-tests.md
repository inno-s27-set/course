---
id: TASK-317
title: Reduce repeated registry exports in isolated registry tests
status: To Do
assignee: []
created_date: '2026-12-30T19:20:28Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_registry.py
documentation:
  - doc-28
  - doc-27
type: enhancement
ordinal: 204000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Registry tests took 16.41 s despite shared template generation in TASK-306. Each test exports from a fresh path, which can prevent reuse.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Show fewer Nickel evaluations for unchanged registry inputs on the same test selection and record paired timings in doc-28.
- [ ] #2 Local edits to registry inputs and imports still affect validation, and subsequent checkouts start clean.
- [ ] #3 Registry tests pass individually for edit and isolation cases and together as a module.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
