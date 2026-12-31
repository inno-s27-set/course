---
id: TASK-326
title: Keep curriculum, assumption and practice evidence targets as records
status: To Do
assignee: []
created_date: '2026-12-31T14:17:30Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - design/curriculum/coverage-types.ncl
documentation:
  - doc-30
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Curriculum decisions and evidence discard registry metadata before checking prerequisites and coverage. The competency shorthand also converts the whole registry to IDs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Knowledge decisions, competency prerequisites, assumption coverage, SWP evidence and PLAN-02 practice evidence use records for resolved targets through validation.
- [ ] #2 Unknown targets fail and explicit unresolved prerequisites remain visible. Tests preserve coverage, progression and both explorer datasets.
- [ ] #3 The knowledge and prerequisite examples in design/model.md use the migrated syntax.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
