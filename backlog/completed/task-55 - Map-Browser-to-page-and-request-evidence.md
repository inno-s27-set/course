---
id: TASK-55
title: Map Browser to page and request evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:19:00Z'
updated_date: '2026-12-20T23:32:31Z'
labels:
  - topics
  - elefant
dependencies: []
references:
  - design/topics/browser.md
  - design/model.md
modified_files:
  - design/capabilities/README.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/software/sw/SW-001.md
  - design/topics/browser.md
  - design/capabilities/cap/CAP-016.md
  - design/exercises/ex/EX-007.md
ordinal: 55000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Elefant authoring pass. Extend the Containers and Networking examples to design/topics/browser.md so instructors can trace a student decision to evidence. Compare visible counts with the vote request and response. What follows without debugging frontend code? Keep course-wide migration in TASK-16.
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
Compare the vote exchange with a distinct post-close results read. Trace existing page checks, then regenerate and validate.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Separate vote acknowledgement from post-close display in EX-007. Keep the existing guided OP-006 walkthrough and sampled repeat check unchanged. All three renderers and drift checks passed, as did the competencies, tools and weeks suites. No live rehearsal with the specification-only pilot.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Separate vote acknowledgement from post-close display in EX-007. Keep the existing guided OP-006 walkthrough and sampled repeat check unchanged. Generated reviews and design checks passed. Runtime support remains untested.
<!-- SECTION:FINAL_SUMMARY:END -->
