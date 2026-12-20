---
id: TASK-59
title: Map Testing to vote-count test adequacy
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:19:05Z'
updated_date: '2026-12-20T23:36:30Z'
labels:
  - topics
  - elefant
dependencies: []
references:
  - design/topics/testing.md
  - design/model.md
modified_files:
  - design/capabilities/README.md
  - design/concepts/README.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/software/sw/SW-001.md
  - design/software/sw/SW-002.md
  - design/topics/testing.md
  - design/weeks/WEEK-07/README.md
  - design/weeks/WEEK-07/plan.toml
  - design/capabilities/cap/CAP-018.md
  - design/concepts/concept/CONCEPT-007.md
  - design/exercises/ex/EX-009.md
ordinal: 59000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Elefant authoring pass. Extend the Containers and Networking examples to design/topics/testing.md so instructors can trace a student decision to evidence. Why does a total-only test miss an ignored A-to-B change? Compare checking both choice counts. Keep course-wide migration in TASK-16.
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
Compare two supplied oracles against compliant and defective tallies. Link the existing Week 7 test outcome without treating explanation as execution. Render and test.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Map OP-008 to W7-05 and use EX-009 to compare the same action under two oracles. Keep the claim review separate from running a test. All three renderers and drift checks passed, as did the competencies, tools and weeks suites. No live rehearsal with the specification-only pilot.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Map OP-008 to W7-05 and use EX-009 to compare the same action under two oracles. Keep the claim review separate from running a test. Generated reviews and design checks passed. Runtime support remains untested.
<!-- SECTION:FINAL_SUMMARY:END -->
