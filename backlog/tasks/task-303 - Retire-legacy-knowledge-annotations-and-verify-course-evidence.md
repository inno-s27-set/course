---
id: TASK-303
title: Retire legacy knowledge annotations and verify course evidence
status: To Do
assignee: []
created_date: '2026-12-30T09:56:46Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-300
  - TASK-301
  - TASK-302
references:
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/helpers/plans.py
  - design/helpers/tests
  - design/operations.md
  - design/model.md
  - design/helpers/README.md
  - design/AGENTS.md
  - design/curriculum/progression.md
documentation:
  - doc-24
ordinal: 180000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the weekly plans and pinned materials use doc-24, retaining two authoring formats would let authors separate a performance from the relationship it belongs to again. Reviewers need to see that the migration preserves the evidence behind each claim and any genuine gaps.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Nickel and Python enforce doc-24 across the course. Legacy operation knowledge annotations, relationship concepts and principles lists, old weekly target forms and migration fallbacks are gone. Regression tests reject obsolete declarations even when empty and retain valid supporting actions and quiz exceptions.
- [ ] #2 Author guides, examples and maintained fixtures agree on the final syntax and actor rules. They describe practice as attempting a performance, cover recognition, recall, explanation and application, and distinguish introducing an item from assessing a student response.
- [ ] #3 Compare knowledge and level evidence with fb1299e and its pinned materials by source, operation, relationship, item, action and exact level. Explain additions, removals and unresolved claims without publishing private content. Check for lost guidance, changed cases, altered tool claims and duplicate checks or minutes.
- [ ] #4 All eleven plans, relevant Nickel and Python tests, pinned lecture, lab and quiz checks, regenerated reports and drift checks pass. Weekly intent, progression, coverage, prerequisites and revision agree on the supported evidence with grading and sampling unchanged.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
