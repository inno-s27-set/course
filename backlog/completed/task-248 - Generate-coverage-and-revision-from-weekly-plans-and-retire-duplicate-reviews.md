---
id: TASK-248
title: Generate coverage and revision from weekly plans and retire duplicate reviews
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T13:35:31Z'
updated_date: '2026-12-27T15:16:58Z'
labels:
  - curriculum
dependencies:
  - TASK-246
  - TASK-247
documentation:
  - doc-13
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/coverage.md
  - design/curriculum/coverage-types.ncl
  - design/curriculum/coverage.ncl
  - design/curriculum/reviews/PLAN-01.ncl
  - design/curriculum/reviews/PLAN-02.ncl
  - design/curriculum/reviews/PLAN-03.ncl
  - design/curriculum/reviews/PLAN-04.ncl
  - design/curriculum/reviews/PLAN-05.ncl
  - design/curriculum/reviews/PLAN-06.ncl
  - design/curriculum/reviews/PLAN-07.ncl
  - design/curriculum/reviews/PLAN-08.ncl
  - design/curriculum/reviews/PLAN-09.ncl
  - design/curriculum/reviews/PLAN-10.ncl
  - design/curriculum/reviews/PLAN-11.ncl
  - design/curriculum/reviews/README.md
  - design/curriculum/reviews/findings.md
  - design/curriculum/reviews/inventory.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/coverage.ncl
  - design/helpers/render/progression.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_revision.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/model.md
  - design/revision.md
ordinal: 158000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the evidence has authoritative owners, both reports can follow the weekly plan imports and shared records. The current fallback for missing reviews would otherwise conceal omissions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Both renderers work without curriculum/reviews/PLAN-*.ncl. A regression test changes one teaching source and verifies both applicable outputs without double counting.
- [x] #2 Compare all eleven weeks against the baseline and explain every changed finding, limit or revision prompt. Generated source links resolve to the new owners.
- [x] #3 Remove the eleven coverage files, obsolete loading logic and stale guidance. Preserve unrelated readiness reviews and notes.
- [x] #4 Regenerate both reports and pass the coverage tests, both renderer --check commands and link checks.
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
1. Compare the legacy and plan-derived events and reports across all eleven weeks.
2. Switch analysis to weekly_events, update tests and citations, then retire the action files and contract.
3. Regenerate reports and verify drift, links and affected tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Both reports now consume weekly_events. Progression explicitly keeps scheduled events only. Removed the action loader, contract and eleven files after checking the legacy exports. The inventory records all eleven weeks against c02bcdba. Four planned refinements remove three duplicate paths and one generic debugger prompt. All 625 retained paths keep their judgments, and all weekly limit text matches. Verified eleven plan-owned source links and redirected historical findings links.

45 tests and 78 subtests passed across coverage, weekly evidence, knowledge, operation levels and progression. Coverage, revision and scope --check passed without the old files. Local Markdown and HTML links and anchors and git diff --check passed. Full repository suite not run. Both report builds require the private quiz checkout.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Regenerated instructor coverage and student revision from weekly plans and shared records. One-operation regression verifies both reports update without duplication. The eleven-week comparison, focused suites, renderer drift checks and local link checks passed. Private assessment access is required to rebuild.
<!-- SECTION:FINAL_SUMMARY:END -->
