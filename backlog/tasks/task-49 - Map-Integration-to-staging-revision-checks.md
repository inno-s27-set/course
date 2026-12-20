---
id: TASK-49
title: Map Integration to staging revision checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:18:52Z'
updated_date: '2026-12-20T23:25:22Z'
labels:
  - topics
  - elefant
dependencies: []
references:
  - design/topics/integration.md
  - design/model.md
modified_files:
  - design/capabilities/README.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/exercises/ex/EX-002.md
  - design/software/sw/SW-001.md
  - design/software/sw/SW-002.md
  - design/topics/integration.md
  - design/capabilities/cap/CAP-012.md
  - design/capabilities/cap/CAP-013.md
  - design/exercises/ex/EX-004.md
ordinal: 49000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Elefant authoring pass. Extend the Containers and Networking examples to design/topics/integration.md so instructors can trace a student decision to evidence. Compare a passing workflow (OP-014) with the deployed revision (OP-009). Check Week 4 and EX-002. Keep course-wide migration in TASK-16.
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
Compare run, checkout and served revision. Map the existing Week 4 deployment and EX-002 prerequisite to build identity, leaving workflow comparison proposed. Regenerate and verify.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Keep workflow evidence in proposed EX-004. Require runtime identity in EX-002 because the existing guided build check precedes assumed redeployment. All three renderers and drift checks passed, as did the competencies, tools and weeks suites. No live rehearsal with the specification-only pilot.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Keep workflow evidence in proposed EX-004. Require runtime identity in EX-002 because the existing guided build check precedes assumed redeployment. Generated reviews and design checks passed. Runtime support remains untested.
<!-- SECTION:FINAL_SUMMARY:END -->
