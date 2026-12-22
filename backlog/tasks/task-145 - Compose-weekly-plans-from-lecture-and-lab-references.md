---
id: TASK-145
title: Compose weekly plans from lecture and lab references
status: To Do
assignee: []
created_date: '2026-12-22T21:50:13Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-143
references:
  - design/plans/plan/PLAN-007/plan.ncl
  - lectures/lecture-07/coverage.ncl
documentation:
  - doc-6
ordinal: 102000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
PLAN-007 still schedules lecture sections and lab exercises directly. Moving the schedule requires existing briefs, checks and workload reports to resolve their sources consistently.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A reference-based plan retains weekly intent, prerequisites, outcome alignment and checks. Lecture material owns section timing and sequence, and the referenced lab owns its schedule.
- [ ] #2 Fixture reports resolve scheduled activities, outcomes, tools, budgets and checks once, preserving source IDs and slide provenance. Existing summary and legacy plans remain readable during migration.
- [ ] #3 Tests distinguish an absent private checkout from a broken reference in an available lab. Course-only checks report unavailable evidence and full validation verifies the pinned sources.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
