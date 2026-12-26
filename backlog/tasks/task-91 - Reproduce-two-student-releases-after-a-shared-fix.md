---
id: TASK-91
title: Reproduce two student releases after a shared fix
status: To Do
assignee: []
created_date: '2026-12-21T12:29:24Z'
updated_date: '2026-12-26T08:23:27Z'
labels: []
dependencies: []
references:
  - design/risks/risk/incorrect_starting_state.md
ordinal: 52000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Private branches and fresh exports can lose fixes or expose solutions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Rebuild two public starting states from recorded revisions after one shared correction and verify intended faults and required history.
- [ ] #2 Demonstrate detection, withdrawal and clean replacement of a faulty export in a private rehearsal.
- [ ] #3 Record the responsible role, evidence, remaining gaps and next review in each referenced risk.
- [ ] #4 Compare a rebuilt student export with a clone at the recorded published commit. Detect an intentional difference and identify any missing release data that prevents comparison.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
