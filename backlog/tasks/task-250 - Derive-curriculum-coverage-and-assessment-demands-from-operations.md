---
id: TASK-250
title: Derive curriculum coverage and assessment demands from operations
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T16:47:49Z'
updated_date: '2026-12-27T17:40:29Z'
labels:
  - design
  - assessment
dependencies:
  - TASK-249
references:
  - design/helpers/course_coverage.py
documentation:
  - doc-14
modified_files:
  - design/coverage.md
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_operation_coverage.py
  - design/plans/review.md
  - design/revision.md
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The knowledge index and Python reports read flat links and explicit annotations. Migrated sources need traceable coverage without parallel authoring or inflated counts.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel indexes and Python validation, coverage and progression expose operation-specific actions, indicator levels, source, guidance, timing and role with stable check rollups.
- [x] #2 Tests distinguish assumptions, introductions, practice, assessment and incidental tool use. Alternative solution steps do not become mandatory grading or entry prerequisites.
- [x] #3 Remove all teaching-evidence readers and fallback logic. Tests derive coverage solely from remaining sources and accept gaps from deleted annotations without reconstruction or parity checks.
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
1. Derive operation objectives and ordered check rollups from exported records in Nickel and Python. 2. Preserve source and timing through coverage, refinements and progression without treating solution details as entry requirements. 3. Exercise migrated fixtures and remaining course sources, verify generated reports and run tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept operation occurrences separate for source tracing and grouped assessment demands by week, check, target and evidence stream. Each check retains its own timing. Solution requirements describe one method and create no entry demands. Incidental student tool use earns no practice credit, reducing demand paths from 367 to 287. Explicit tested tools and demonstrations remain visible. TASK-249 had already removed teaching annotations and readers. Verified their absence without reconstructing lost coverage.

All 315 tests and 424 subtests passed in grouped pytest runs, including course-wide Nickel and Python occurrence comparisons. All 11 plans validated. Coverage, revision, scope, prerequisites, competencies, readiness, tools and briefs passed drift checks after regeneration. Refreshed the stale Week 7 tools link and readiness digest. Git whitespace checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Derived knowledge actions and exact indicator levels from operations in the Nickel index and Python reviews. Repeated targets retain their sources and count once per check. All tests, plan validation and relevant report checks passed. Legacy flat checks remain supported for the separate migration tasks.
<!-- SECTION:FINAL_SUMMARY:END -->
