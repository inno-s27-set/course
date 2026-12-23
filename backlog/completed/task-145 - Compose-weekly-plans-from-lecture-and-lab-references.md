---
id: TASK-145
title: Compose weekly plans from lecture and lab references
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:50:13Z'
updated_date: '2026-12-23T00:18:56Z'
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
modified_files:
  - design/AGENTS.md
  - design/curriculum/tools.md
  - design/exercises/week-7.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/relationships.md
  - design/helpers/render_readiness.py
  - design/helpers/render_tools.py
  - design/helpers/test_exercises.py
  - design/helpers/test_plans.py
  - design/helpers/test_readiness.py
  - design/helpers/test_registry.py
  - design/helpers/test_tools.py
  - design/plans/plan/PLAN-007/plan.ncl
  - design/plans/review.md
  - lectures/lecture-07/README.md
  - lectures/lecture-07/session.ncl
ordinal: 102000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
PLAN-007 still schedules lecture sections and lab exercises directly. Moving the schedule requires existing briefs, checks and workload reports to resolve their sources consistently.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A reference-based plan retains weekly intent, prerequisites, outcome alignment and checks. Lecture material owns section timing and sequence, and the referenced lab owns its schedule.
- [x] #2 Fixture reports resolve scheduled activities, outcomes, tools, budgets and checks once, preserving source IDs and slide provenance. Existing summary and legacy plans remain readable during migration.
- [x] #3 Tests distinguish an absent private checkout from a broken reference in an available lab. Course-only checks report unavailable evidence and full validation verifies the pinned sources.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Move the ordered session into Lecture 7 and pass outcome links from PLAN-007. Keep the existing private lab import.
2. Verify the composed schedule, public-only availability and pinned lab sources with regression tests.
3. Refresh author guidance and generated reviews, then compare lecture and report outputs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Lecture 7 exports a standalone session. PLAN-007 attaches weekly outcomes by activity ID and retains its existing private lab import. This keeps the deck and reports on the same sequence while preserving summary plans. The source check validates public sessions separately and checks the labs revision and Nickel changes before full evaluation.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Week 7 imports both schedules. All 11 pinned plans, 101 design tests, renderer drift checks, lab README checks and the lecture build passed. Rechecked all nine tool tests after updating source links. Deck JSON and PDF text were unchanged. Full reports require the private labs. Other lectures still use summaries pending migration.
<!-- SECTION:FINAL_SUMMARY:END -->
