---
id: TASK-251
title: Render operation-based checks for students, TAs and course authors
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T16:47:51Z'
updated_date: '2026-12-27T17:49:53Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-249
references:
  - design/helpers/render/render_scope.py
documentation:
  - doc-14
modified_files:
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render/render_briefs.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/test_check_rendering.py
  - design/helpers/tests/test_competencies.py
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current renderers read check-level evidence and expect direct software requirements. Authors need acceptance criteria and a sample solution while student materials must keep answers private.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Student output retains question order and multiline prompts without private instructions, hints, criteria or solutions. TA output shows expected outcomes, optional assistance and limitations, and labels the sequence as one valid method.
- [x] #2 Instructor, competency and review views use operation-derived objectives and consistent format labels. Exercise briefs inherit capabilities without duplicate entries or false gaps, and standalone needs remain visible.
- [x] #3 Rendering tests cover exercise, lab and plan checks, alternative valid methods and absent optional fields.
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
1. Preserve ordered multiline student prompts and add private instructor guidance for exercise and standalone checks. 2. Share readable format labels and operation objectives across views, and use exercise capabilities for migrated checkpoints. 3. Test exported fixtures across owners, update author guidance and verify generated views and helper tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Student pages use only numbered prompts, with continuation lines indented inside each question. TA pages separate the expected outcome from one acceptable method and include optional help only when supplied. Operation levels can supply competency owners without repeating them in check-targets. Explicit broad review links and legacy checks remain supported during migration. Migrated exercise questions use the capabilities already listed for the exercise. Standalone checks retain their own software requirements.

All 321 tests and 424 subtests passed across the helper and wiki suites. Scope, competency HTML, implementation briefs, readiness and all lab README drift checks passed with no generated changes. The revised README checkpoint example exported through the Nickel contract. Git whitespace checks passed. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Rendered ordered student prompts and private TA guidance for operation-based checks. Shared format labels and derived objectives across instructor and competency views, and removed false software gaps for migrated checkpoints. Verified privacy, alternative methods, optional fields and standalone requirements with exported fixtures. All tests and affected drift checks passed. Course source migration remains in TASK-252 and TASK-253.
<!-- SECTION:FINAL_SUMMARY:END -->
