---
id: TASK-319
title: Profile remaining weekly plan evaluations by source
status: To Do
assignee: []
created_date: '2026-12-30T19:20:30Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/plans
documentation:
  - doc-28
  - doc-27
type: spike
ordinal: 206000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Plans took 59.28 s after TASK-313. The first shared load contributes to the 9.68 s local briefs test. Lecture ownership took 7.90 s and several edited checkouts took about 5 s each.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Report call counts and elapsed time by test and source for baseline loads, lecture ownership, drafts and edited checkouts.
- [ ] #2 Separate necessary invalidations from repeated work using source and import evidence, including checkpoint, topic and prerequisite edits.
- [ ] #3 Record the highest-value safe opportunity or evidence against further reuse in doc-28, including a comparison with uncached validation.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
