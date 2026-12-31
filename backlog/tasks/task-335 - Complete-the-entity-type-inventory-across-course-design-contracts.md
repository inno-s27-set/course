---
id: TASK-335
title: Complete the entity-type inventory across course design contracts
status: To Do
assignee: []
created_date: '2026-12-31T15:54:23Z'
labels:
  - nickel
dependencies: []
references:
  - design/model.md
documentation:
  - doc-31
  - doc-30
ordinal: 170000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Plans and other course catalogues use their own conventions for identity. A documented boundary keeps independently addressable definitions discoverable without tagging arbitrary records containing an ID.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The course model lists the owning contract, identity scope and exported type for each entity family, accounting for plans, curriculum records, assumptions, constraints, risks, pain points, success thresholds and decisions.
- [ ] #2 Remaining independently identifiable Nickel definitions outside teaching, assessment, wiki and competency contracts enforce the documented defaults. Exclusions explain which records are projections or property groups.
- [ ] #3 Tests cover a valid default and a conflicting type for each additional family. Existing identities, references and rendered outputs are preserved.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
