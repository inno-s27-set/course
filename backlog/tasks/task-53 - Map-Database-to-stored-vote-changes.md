---
id: TASK-53
title: Map Database to stored vote changes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:18:57Z'
updated_date: '2026-12-20T23:30:31Z'
labels:
  - topics
  - elefant
dependencies: []
references:
  - design/topics/database.md
  - design/model.md
modified_files:
  - design/capabilities/README.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/helpers/test_competencies.py
  - design/software/sw/SW-001.md
  - design/software/sw/SW-002.md
  - design/topics/database.md
  - design/weeks/WEEK-07/README.md
  - design/weeks/WEEK-07/plan.toml
  - design/capabilities/cap/CAP-015.md
  - design/exercises/ex/EX-006.md
ordinal: 53000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Elefant authoring pass. Extend the Containers and Networking examples to design/topics/database.md so instructors can trace a student decision to evidence. Which rows explain both counts when Ana switches to B and Ben stays on A? Check the Week 7 walkthrough. Keep course-wide migration in TASK-16.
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
Use current choices and an unrelated poll as a control. Map row inspection and SQL in the existing Week 7 walkthrough, preserving sampled and optional checks. Regenerate and test.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The guide query returned exactly the expected two rows before and after the switch in an in-memory SQLite fixture with poll 18 present.

Separate current choices in EX-006 from retained submission attempts. Map existing guided Week 7 steps once and keep the optional SQL comparison distinct from grading. All three renderers and drift checks passed, as did the competencies, tools and weeks suites. No live rehearsal with the specification-only pilot.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Separate current choices in EX-006 from retained submission attempts. Map existing guided Week 7 steps once and keep the optional SQL comparison distinct from grading. Generated reviews and design checks passed. Runtime support remains untested.
<!-- SECTION:FINAL_SUMMARY:END -->
