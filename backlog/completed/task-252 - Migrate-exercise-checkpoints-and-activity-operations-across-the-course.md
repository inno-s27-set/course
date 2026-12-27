---
id: TASK-252
title: Migrate exercise checkpoints and activity operations across the course
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T16:47:53Z'
updated_date: '2026-12-27T19:17:59Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-250
  - TASK-251
references:
  - labs/lab-04/lab/exercises/exercise-03/exercise.ncl
documentation:
  - doc-14
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab 04 route-demo illustrates repeated authoring across activities and assessment. All exercises and shared activity sources need consistent operation semantics.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All draft and implemented checkpoints, including Labs 03, 04 and 07, use doc-14 with stable IDs. Shared lecture and lab activity operations use the new knowledge and competency fields with original teaching roles preserved.
- [x] #2 Exercise and activity migrations use only surviving source material. No teaching-evidence annotation is copied into operations, objectives or review records.
- [x] #3 Route-demo covers the original results, repaired bindings, direct poll response, matching event and hypothetical laptop-only failure. Tests allow equivalent solutions and distinguish tool use from assessment.
- [x] #4 Regenerated lab and course outputs agree with the labs submodule revision.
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
1. Map surviving exercise checks and lecture/lab operations to doc-14, preserving identities, roles and explicit targets. 2. Verify route-demo and equivalent methods with course-source regression tests. 3. Regenerate student and course views, coordinate submodule pins, run validation and record results.

4. Review migrated IDs and roles, verify lookup of checkpoint operations, reuse the registry during validation and run regression checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated all nine exercise questions and the shared activities in Labs 03, 04 and 07 and Lectures 03 and 07. Kept broad links without a mapped proficiency level at activity scope. Separate assume operations preserve prerequisite actions without turning them into student practice. Preserved explicit tested-tools, moved the missing-ID control into exercise capabilities and kept the written practice response at unknown guidance. Used the surviving sources and doc-14 only. Standalone lecture exports now resolve registry IDs. Isolated checkouts exposed duplicate application of Nickel contracts through different import paths.

Review found that the lab index omitted checkpoint operation IDs and validators repeatedly loaded the helper registry even when supplied a checkout registry. Indexed each validated solution step, passed the registry through plan and lab validation, and corrected the author guidance. Verified all nine checkpoint IDs and their solution lookups, 79 activity operations, 11 weekly plans, isolated lab pages and eight course view drift checks. The helper suite passed 302 tests and 385 subtests. The final focused rerun including the additional registry regression passed 23 tests and 61 subtests.

Reverified after TASK-253 at course d65471c with labs 4489cfa and lectures 30993ca. Compared the exercise check keys and order against the pre-migration labs sources. All nine IDs are stable and all 20 solution operations resolve in the lab index. Existing activity roles were retained with separate assumptions. All 11 plans validated. Student README checks for Labs 03, 04 and 07 and all eight course view checks passed. The operation coverage and plan suites passed 54 tests and 65 subtests. This recheck used the focused suites. TASK-254 owns the final course-wide run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated nine exercise checks and shared lab and lecture activities in e3f788a using surviving sources. Preserved IDs and teaching roles. Route-demo accepts equivalent methods and distinguishes tool use from assessed proficiency. All scoped tests and generated views passed against the current pins. Course-wide legacy syntax removal remains in TASK-254.
<!-- SECTION:FINAL_SUMMARY:END -->
