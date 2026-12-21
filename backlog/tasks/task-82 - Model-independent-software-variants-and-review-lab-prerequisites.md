---
id: TASK-82
title: Model independent software variants and review lab prerequisites
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T09:55:18Z'
updated_date: '2026-12-21T09:58:13Z'
labels: []
dependencies: []
references:
  - design/model.md
modified_files:
  - design/software/sv/SV-001.md
  - design/software/sv/SV-002.md
  - design/software/sv/SV-003.md
  - design/AGENTS.md
  - design/README.md
  - design/course-decisions/cdr/CDR-002.md
  - design/delivery/lab-lifecycle.md
  - design/exercises/README.md
  - design/glossary.md
  - design/helpers/README.md
  - design/helpers/relationships.md
  - design/helpers/render_scope.py
  - design/helpers/test_plans.py
  - design/model.md
  - design/plans/PLAN-003/README.md
  - design/plans/PLAN-003/plan.toml
  - design/plans/PLAN-004/README.md
  - design/plans/PLAN-004/plan.toml
  - design/software/README.md
  - design/software/sw/SW-001.md
ordinal: 43000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Application-wide evidence obscures which Lecture Polls implementation students actually use. Instructors need to bound each lab independently of release order and spot knowledge demanded too early.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Model and guides distinguish software, variants, builds and independent product requirements.
- [x] #2 Scheduled exercises select scoped Lecture Polls variants with separate capability evidence and learning dependencies.
- [x] #3 Plan reviews expose selections and detect invalid links and preparation gaps with regression tests.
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
1. Extend the model, glossary and relationship guide using the existing release process.
2. Split the pilot evidence into variant records and select storage and reachability variants in scheduled investigations.
3. Render and test activity selections and earlier teaching evidence, then regenerate and verify reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Activity selections keep exercises reusable and variant assumptions separate from coverage. The latest mapped practice takes precedence over exposure. Missing mappings warrant review because coverage is partial. Shared environment evidence stays on SW-002. All 37 tests, three renderer drift checks, 394 local links and design whitespace checks passed. No runnable application exists to rehearse. An unrelated pre-existing whitespace issue in syllabus.md was left untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added independent variant records and preparation reviews for the storage and staging plans. Preserved the full pilot as an unscheduled reference. Design validation passed. Exact product requirements and build evidence remain in the product workflow.
<!-- SECTION:FINAL_SUMMARY:END -->
