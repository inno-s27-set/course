---
id: TASK-321
title: Profile repeated validation in operation checks and relationships
status: To Do
assignee: []
created_date: '2026-12-30T19:20:33Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_relationships.py
documentation:
  - doc-28
  - doc-27
type: spike
ordinal: 208000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Operation checks and relationships took 18.89 s combined. Earlier profiling attributed most time to Nickel, but the current split is unknown.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Measure evaluator counts, evaluator time and remaining time for each module alone and together.
- [ ] #2 Distinguish repeated unchanged inputs from intentional contract failures and source changes.
- [ ] #3 Record a reproducible recommendation in doc-28 with estimated savings and coverage risks, or explain why reuse is unsafe.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
