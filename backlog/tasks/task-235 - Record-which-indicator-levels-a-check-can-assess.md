---
id: TASK-235
title: Record which indicator levels a check can assess
status: To Do
assignee: []
created_date: '2026-12-26T18:11:33Z'
labels:
  - curriculum
dependencies:
  - TASK-232
references:
  - design/contracts.ncl
  - design/curriculum/competencies.ncl
documentation:
  - doc-11
ordinal: 158000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A check can sample a subset of intended performances with more guidance than the outcome allows. TASK-221 needs a way to distinguish that opportunity from actual individual attainment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Checks keep outcome links and accept named level references in assesses. Each claim is traceable to the evidence and guidance or limits.
- [ ] #2 Tests cover a check sampling multiple outcomes and a guided check sampling only one indicator below the intended level. Invalid references fail validation.
- [ ] #3 Existing check classifications remain available. Reviews distinguish supported levels from unresolved mappings and do not infer student attainment or change grading rules.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
