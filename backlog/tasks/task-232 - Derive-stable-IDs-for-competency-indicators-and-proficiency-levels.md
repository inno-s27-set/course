---
id: TASK-232
title: Derive stable IDs for competency indicators and proficiency levels
status: To Do
assignee: []
created_date: '2026-12-26T18:10:32Z'
updated_date: '2026-12-26T18:11:31Z'
labels:
  - curriculum
dependencies: []
references:
  - design/competencies/competency.ncl
  - design/registry.ncl
documentation:
  - doc-10
  - doc-11
ordinal: 155000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-225 made indicators addressable by key. After Nickel evaluation, a selected level retains only performance and evidence, so consumers cannot identify its owning indicator or competency.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every indicator and level has a unique derived ID such as IND@CMP:inspect-stored-state//compare-rows and LVL@CMP:inspect-stored-state//compare-rows/intermediate. Reordering or editing prose preserves IDs.
- [ ] #2 Authors can select a level ID by competency, indicator and level keys in Nickel without typing the ID. Existing competency IDs and descriptor access remain valid.
- [ ] #3 Tests round-trip references to their definitions and reject unknown or mismatched keys, including repeated indicator keys across competencies.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
