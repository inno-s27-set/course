---
id: TASK-233
title: Target indicator levels in weekly learning outcomes
status: To Do
assignee: []
created_date: '2026-12-26T18:11:31Z'
labels:
  - curriculum
dependencies:
  - TASK-232
references:
  - design/contracts.ncl
  - design/plans
documentation:
  - doc-11
ordinal: 156000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Whole competency targets obscure which actions students should perform in a given situation. One outcome can require different proficiency levels across indicators.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Outcome targets accept nonempty arrays of named level references, including multiple indicators at different levels. Unknown references and duplicate targets fail validation.
- [ ] #2 Detailed plans use justified mappings or explicitly identify unresolved legacy targets. Bloom level, criteria, limits and prerequisites retain their meanings.
- [ ] #3 Tests and generated reviews show each intended indicator and level while preserving competency groupings.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
