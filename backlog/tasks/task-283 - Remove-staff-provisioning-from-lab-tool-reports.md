---
id: TASK-283
title: Remove staff provisioning from lab tool reports
status: To Do
assignee: []
created_date: '2026-12-29T11:28:01Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/helpers/render/render_tools.py
documentation:
  - doc-21
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Staff provisioning duplicates operation inventories and is no longer a curriculum metric. Missing supply entries currently create readiness gaps even when student work is fully specified.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Labs 01–10, fixtures and shared contracts contain no staff-tools mapping or replacement provisioning inventory.
- [ ] #2 Tool reports, readiness checks and evidence fingerprints no longer depend on staff supply or flag its absence.
- [ ] #3 Tests and regenerated reports preserve operation-based tool roles, practice and assessment coverage, including incomplete drafts.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
