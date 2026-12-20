---
id: TASK-57
title: Map Security to poll ownership checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:19:02Z'
updated_date: '2026-12-20T23:34:34Z'
labels:
  - topics
  - elefant
dependencies: []
references:
  - design/topics/security.md
  - design/model.md
modified_files:
  - design/capabilities/README.md
  - design/concepts/README.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/software/sw/SW-001.md
  - design/software/sw/SW-002.md
  - design/topics/security.md
  - design/capabilities/cap/CAP-017.md
  - design/concepts/concept/CONCEPT-006.md
  - design/exercises/ex/EX-008.md
ordinal: 57000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Elefant authoring pass. Extend the Containers and Networking examples to design/topics/security.md so instructors can trace a student decision to evidence. Compare two teachers closing the same poll. How can students verify a rejected attempt leaves voting open? Keep course-wide migration in TASK-16.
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
Distinguish identity from permission with seeded accounts and observable state transitions. Compare the Week 5 summary, then render and test.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Add an authorization distinction and EX-008 with positive and negative controls. Preserve the Week 5 exercise and keep the poll variant unscheduled. All three renderers and drift checks passed, as did the competencies, tools and weeks suites. No live rehearsal with the specification-only pilot.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Add an authorization distinction and EX-008 with positive and negative controls. Preserve the Week 5 exercise and keep the poll variant unscheduled. Generated reviews and design checks passed. Runtime support remains untested.
<!-- SECTION:FINAL_SUMMARY:END -->
