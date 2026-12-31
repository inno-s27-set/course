---
id: TASK-329
title: Project wiki record references into cycle-safe links
status: To Do
assignee: []
created_date: '2026-12-31T14:17:33Z'
labels:
  - nickel
dependencies: []
references:
  - wiki/catalog.ncl
documentation:
  - doc-30
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Wiki articles and worked examples discard target metadata that the renderer looks up again. Reciprocal links make recursive export unsafe.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Related terms, shared members, prerequisites and example topics and terms use canonical records through validation. Unknown and wrong-kind references fail.
- [ ] #2 Link projections include the needed titles, pages and anchors without expanding nested relationships. Tests render both server links, shared terms and nested topic paths.
- [ ] #3 Wiki pages and registry identities remain stable, the wiki builds independently of design and wiki/CONTRIBUTING.md shows the migrated syntax.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
