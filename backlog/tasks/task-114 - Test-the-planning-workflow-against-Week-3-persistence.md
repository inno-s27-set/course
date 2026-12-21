---
id: TASK-114
title: Test the planning workflow against Week 3 persistence
status: To Do
assignee: []
created_date: '2026-12-21T15:36:19Z'
labels:
  - curriculum
dependencies:
  - TASK-113
  - TASK-111
references:
  - design/plans/plan/PLAN-003/plan.toml
documentation:
  - doc-3
ordinal: 75000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A second pilot must show that supplied lookups, environment interventions and missing records work without forcing SQL or tally-specific fields into every plan. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Week 3 includes the standalone recovery and both EX-001 activities with their timings, support, tools and evidence.
- [ ] #2 SV-003 and its brief distinguish restart, replacement, corrected mount, fresh volume and unavailable storage on the relevant environments.
- [ ] #3 Both pilots render together. Tests show no SQL practice from a hidden lookup and no duplicated exercise requirements.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
