---
id: TASK-327
title: Author lecture teaching roles and tool references with records
status: To Do
assignee: []
created_date: '2026-12-31T14:17:31Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - lectures/lecture-07/lecture.ncl
documentation:
  - doc-30
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lecture sessions and slides encode teaching targets as map keys, forcing authors to select IDs and making additional relationship metadata hard to carry.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Session introductions, mentioned and demonstrated tools and session and slide teaching relationships retain registry records and roles.
- [ ] #2 Duplicate targets within one teaching map and invalid roles fail validation. Consumer maps, activity coverage and Lecture 07 slide order are preserved.
- [ ] #3 Lecture authoring examples show the supported relationship form and tests cover session and slide exports.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
