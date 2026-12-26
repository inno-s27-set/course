---
id: TASK-219
title: Publish entry, minimum and target proficiency for SET indicators
status: To Do
assignee: []
created_date: '2026-12-26T10:47:50Z'
updated_date: '2026-12-26T11:10:55Z'
labels:
  - curriculum
dependencies:
  - TASK-218
references:
  - design/curriculum
  - design/competencies/competency.ncl
documentation:
  - doc-10
ordinal: 140000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
SET instructors need to see the entry, minimum and target alongside the performance and evidence for each indicator. Keeping these judgments in the competency record gives the course overview and individual pages one source.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Each diagnosis indicator owns an expectations record with entry, minimum and target in design/competencies/cmp/diagnose_discrepancy.ncl. Pending judgments, no entry requirement and no passing minimum are distinguishable.
- [ ] #2 Generated design/curriculum/expectations.md and CMP pages agree on entry, minimum and target and preserve the existing Software Project mapping.
- [ ] #3 Tests accept equal thresholds and higher targets, reject minimum above target, duplicate indicator keys and invalid levels, and detect stale views.
- [ ] #4 Authoring guidance explains ownership and shows how to record proposed values without changing grading rules.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
