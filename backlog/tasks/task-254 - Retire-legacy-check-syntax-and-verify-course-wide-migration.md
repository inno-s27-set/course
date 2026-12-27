---
id: TASK-254
title: Retire legacy check syntax and verify course-wide migration
status: To Do
assignee: []
created_date: '2026-12-27T16:47:57Z'
updated_date: '2026-12-27T18:35:39Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-252
  - TASK-253
references:
  - design/contracts.ncl
documentation:
  - doc-14
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Retire transitional support and verify that all check owners use the same documented contract. Coverage may decrease when teaching-evidence is discarded.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All production sources, examples, fixtures and author guides use doc-14. Negative tests reject obsolete check fields, free-text kinds and ID-keyed knowledge maps in migrated contexts.
- [ ] #2 Every check is accounted for by owner and ID. Verify teaching-evidence is absent course-wide and validate outputs against remaining sources. No reconciliation or backfill of discarded annotations is required.
- [ ] #3 Full design validation, helper tests, regeneration and applicable Markdown and link checks pass. A second generation produces no changes and the course references the matching labs revision.
- [ ] #4 Remove support for defining checks outside exercises and quizzes. Negative tests reject lab-level and weekly plan check definitions while allowing references to exercises and quizzes.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
