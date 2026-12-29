---
id: TASK-285
title: Move software details out of lab schedules
status: To Do
assignee: []
created_date: '2026-12-29T11:28:04Z'
labels:
  - labs
  - nickel
dependencies: []
references:
  - design/helpers/render/render_readiness.py
documentation:
  - doc-21
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab 03 mixes deployment facts, student tools and unfinished pilot work. Its PostgreSQL service illustrates why student tool use cannot describe the whole deployment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All ten schedules and the shared contract omit environment, stack and software-requirements. Briefs and other consumers work without them.
- [ ] #2 Tool inventories use operations and distinguish missing draft coverage from known tool use. Infrastructure alone grants no practice credit.
- [ ] #3 Setup and exercise sources retain necessary deployment, reset and recovery facts. Unresolved implementation work has linked Backlog records and private details stay private.
- [ ] #4 Pilot evidence still identifies the observed environment. Tests cover missing and incompatible evidence without comparing against removed schedule prose.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
