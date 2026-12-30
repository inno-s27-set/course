---
id: TASK-307
title: Evaluate safe Nickel cache reuse across temporary checkouts
status: To Do
assignee: []
created_date: '2026-12-30T14:07:05Z'
labels:
  - performance
  - testing
dependencies:
  - TASK-305
  - TASK-306
references:
  - design/helpers/plans.py
documentation:
  - doc-26
type: spike
ordinal: 201000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Absolute paths distinguish otherwise equivalent exports. After fixture reuse, determine whether remaining duplicate evaluations justify changing cache semantics.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Quantify remaining equivalent exports, evaluation time and potential savings on the improved serial suite.
- [ ] #2 Probe equivalent copies and divergent relative imports, transitive edits, symlink targets and contracts against uncached results.
- [ ] #3 Record a recommendation in doc-26 with correctness risks, memory costs and evidence for retaining or changing the cache.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
