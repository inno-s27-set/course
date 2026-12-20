---
id: TASK-26
title: Clarify which SET decisions need student trials
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T16:31:55Z'
updated_date: '2026-12-20T16:34:14Z'
labels: []
dependencies: []
modified_files:
  - design/README.md
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/assumptions.md
  - design/constraints.md
  - design/course-decisions/README.md
  - design/course-decisions/cdr/CDR-001.md
  - design/course-decisions/cdr/CDR-002.md
  - design/course-decisions/cdr/CDR-003.md
  - design/course-decisions/cdr/CDR-004.md
  - design/course-decisions/cdr/CDR-005.md
  - design/course-decisions/cdr/CDR-006.md
  - design/course-decisions/cdr/CDR-007.md
  - design/course-decisions/cdr/CDR-008.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.md
  - design/curriculum/competencies.toml
  - design/curriculum/overview.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/scope.toml
  - design/curriculum/weeks.md
  - design/delivery/collaboration.md
  - design/delivery/gym-requirements.md
  - design/delivery/independent-work.md
  - design/delivery/lab-lifecycle.md
  - design/delivery/reference.md
  - design/design-handoff.md
  - design/pilots/week7/week7.md
  - design/tools/render_scope.py
  - design/tools/review.template.html
  - design/topics/architecture.md
  - design/topics/backend.md
  - design/topics/database.md
  - design/topics/integration.md
  - design/topics/networking.md
  - design/topics/observability.md
  - design/topics/quality.md
  - design/topics/security.md
  - design/topics/testing.md
  - design/checks.md
ordinal: 26000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Pilot describes the teaching application, measurements, simulations and technical checks. Staff need to know what remains uncertain and how to resolve it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Current guidance distinguishes student trials from staff checks, simulations and policy review.
- [x] #2 Open checks identify evidence and decisions, separating earlier Debugging Gym work from Lecture Polls.
- [x] #3 Linked headings and generated reviews stay consistent.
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
1. Compare current decisions, assessment protocols and older examples.
2. Index open checks and clarify wording in active guidance without changing policy.
3. Regenerate reviews and check links and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Use pilot for complete rehearsals with students. Name narrower observations and checks directly. Kept historical study paths and internal identifiers stable. No policy changes or live trials.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Linked design/checks.md from the design index and exam guides. Clarified evidence and decisions across active guidance. Both drift checks, six tests, changed Markdown lint and diff checks passed. Offline links passed excluding unrendered HTML template and external line fragments, whose target line ranges were checked separately. Student observations, calibration and institutional confirmation remain pending.
<!-- SECTION:FINAL_SUMMARY:END -->
