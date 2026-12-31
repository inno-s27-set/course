---
id: TASK-334
title: Expose entity-type on wiki and competency definitions
status: To Do
assignee: []
created_date: '2026-12-31T15:54:22Z'
labels:
  - nickel
dependencies: []
references:
  - design/catalog-contracts.ncl
documentation:
  - doc-31
  - doc-30
ordinal: 169000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Registry consumers currently rely on different conventions for wiki terms, competencies and levels. The same definition should be identifiable through its owning contract and the registry.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Topic, concept, principle, tool, example, competency, indicator level and independently keyed indicator definitions receive enforced defaults documented in the type mapping.
- [ ] #2 Tests cover conflicting tags and consistent types through direct and registry access without hand-edited tags or changes to kind, IDs or keys.
- [ ] #3 Registry regeneration works with a stale index. Compact relationship exports, reciprocal wiki links and generated pages retain their existing behavior.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
