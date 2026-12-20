---
id: TASK-51
title: Map Backend to vote handler debugging
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:18:55Z'
updated_date: '2026-12-20T23:28:25Z'
labels:
  - topics
  - elefant
dependencies: []
references:
  - design/topics/backend.md
  - design/model.md
modified_files:
  - design/capabilities/README.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/test_competencies.py
  - design/helpers/test_weeks.py
  - design/software/sw/SW-001.md
  - design/software/sw/SW-002.md
  - design/topics/backend.md
  - design/weeks/WEEK-07/README.md
  - design/weeks/WEEK-07/plan.toml
  - design/capabilities/cap/CAP-014.md
  - design/exercises/ex/EX-005.md
ordinal: 51000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Elefant authoring pass. Extend the Containers and Networking examples to design/topics/backend.md so instructors can trace a student decision to evidence. Which breakpoint values distinguish a bad input from a rule defect when Ana switches choices? Check OP-010 assumptions. Keep course-wide migration in TASK-16.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The guide lists linked reusable members and works through the case, a prediction, observable evidence and a changed-condition question.
- [x] #2 A linked exercise identifies required capabilities and distinguishes available software evidence from gaps or untested assumptions.
- [x] #3 Supported teaching roles, outcomes and checks appear in the relevant plan without double-counting minutes or changing grading. Unscheduled ideas remain proposals.
- [x] #4 Generated reviews are current. Record changed files or revision and results of design/AGENTS.md checks for independent review.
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
Separate the proposed vote breakpoint from Week 6 submissions. Map Week 7 guided debugging, source tracing and assumed patch steps. Preserve legacy coverage tests with a fixture and verify the review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Trace proposed EX-005 separately from the Week 7 submission walkthrough. Map guided source and debugger work and assumed patch use. Share operation extraction so tool coverage still works with granular roles and excludes assumptions. All three renderers and drift checks passed, as did the competencies, tools and weeks suites. No live rehearsal with the specification-only pilot.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Trace proposed EX-005 separately from the Week 7 submission walkthrough. Map guided source and debugger work and assumed patch use. Share operation extraction so tool coverage still works with granular roles and excludes assumptions. Generated reviews and design checks passed. Runtime support remains untested.
<!-- SECTION:FINAL_SUMMARY:END -->
