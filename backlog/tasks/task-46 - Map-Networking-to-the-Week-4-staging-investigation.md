---
id: TASK-46
title: Map Networking to the Week 4 staging investigation
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:04:47Z'
updated_date: '2026-12-20T23:14:26Z'
labels: []
dependencies: []
modified_files:
  - design/capabilities/cap/CAP-006.md
  - design/capabilities/cap/CAP-007.md
  - design/capabilities/cap/CAP-008.md
  - design/capabilities/cap/CAP-009.md
  - design/capabilities/cap/CAP-010.md
  - design/concepts/concept/CONCEPT-004.md
  - design/concepts/concept/CONCEPT-005.md
  - design/exercises/ex/EX-002.md
  - design/principles/prin/PRIN-003.md
  - design/capabilities/README.md
  - design/concepts/README.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.toml
  - design/curriculum/scope.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/handoff.md
  - design/helpers/test_weeks.py
  - design/principles/README.md
  - design/software/sw/SW-001.md
  - design/software/sw/SW-002.md
  - design/topics/networking.md
  - design/topics/observability.md
  - design/weeks/WEEK-04/README.md
  - design/weeks/WEEK-04/plan.toml
  - design/model.md
  - design/topics/containers.md
ordinal: 46000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Extend the Containers pilot so authors can trace a reachability diagnosis to teaching, checks and software requirements.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Networking links reusable members, a worked example and an exercise with capability evidence.
- [x] #2 Week 4 shows activity roles and proposed checks within existing budgets and grading.
- [x] #3 Generated reviews and design tests pass.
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
1. Extract loopback, port publishing and a prediction into the catalogue. 2. Link a worked diagnosis to an exercise and document software gaps. 3. Map the existing 35/35/30 minutes to outcomes, guided practice and samples. Regenerate reviews and verify links and tests.

Review the Week 4 evidence against deployment and logging guidance, reconcile shared topic membership, and test exercise links, budget and proposed check classifications. Regenerate and verify the reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The VM probe to its assigned address changes only the destination. Keeping loopback available after the repair preserves the control. Both demonstrations are proposed samples. Week-specific tests avoid conflating evidence across weeks. All 28 tests, three renderer drift checks, 411 local Markdown links and scoped whitespace checks passed. No runtime rehearsal was possible with the specification-only application.

Review clarified the missing build identifier case and required a known poll ID and distinct events from an isolated stream. The route prompt now elicits the original diagnosis. Shared port membership exposes the Containers overlap without adding lab time. Regression tests cover the exercise split and proposed samples. All 29 design tests, three renderer drift checks and 491 local link checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Mapped Networking and EX-002 to the existing Week 4 budget, guided practice, proposed demonstrations and capability gaps. Generated reviews are current. The application and lab route still need a live rehearsal.

Review fixes make build and request evidence explicit, align shared coverage with the model and preserve the 35/35/30 minute split. All design checks passed. Live staging remains unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
