---
id: TASK-235
title: Record which indicator levels a check can assess
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T18:11:33Z'
updated_date: '2026-12-26T20:21:35Z'
labels:
  - curriculum
dependencies:
  - TASK-232
references:
  - design/contracts.ncl
  - design/curriculum/competencies.ncl
documentation:
  - doc-11
modified_files:
  - design/contracts.ncl
  - design/curriculum/competencies.html
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/check-levels.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/test_competencies.py
  - design/model.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
ordinal: 158000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A check can sample a subset of intended performances with more guidance than the outcome allows. TASK-221 needs a way to distinguish that opportunity from actual individual attainment.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Checks keep outcome links and accept named level references in assesses. Each claim is traceable to the evidence and guidance or limits.
- [x] #2 Tests cover a check sampling multiple outcomes and a guided check sampling only one indicator below the intended level. Invalid references fail validation.
- [x] #3 Existing check classifications remain available. Reviews distinguish supported levels from unresolved mappings and do not infer student attainment or change grading rules.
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
1. Accept optional named levels on checks and validate them in weekly plans and lab sources.
2. Show explicit levels, differences from linked targets and unresolved mappings alongside existing evidence and classifications.
3. Exercise multi-outcome and guided partial checks, regenerate reviews and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept assesses optional because a competency link or grade alone cannot justify a proficiency claim. Named levels resolve against the registry in plan, lab and exercise checks. Weekly and competency reviews retain evidence, support limits and classifications, compare exact targets and flag unresolved links. The worked checks are fixtures so existing prompts and grading stay unchanged. Normalized multiline evidence to keep each check on one Markdown row.

Validated all 11 plans and regenerated design views. Wiki, design and lab README drift checks passed. After correcting the multiline row assertion, the two changed test files passed 36 tests and 28 subtests and the remaining suite passed 203 tests and 210 subtests. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Checks can name the levels a prompt can reveal. Reviews distinguish explicit opportunities, unsampled targets and unresolved mappings without inferring attainment or changing grading. Worked multi-outcome and guided partial checks and invalid references are covered by tests. Existing checks remain unresolved pending evidence-based mapping. All 239 tests and 238 subtests passed across two runs.
<!-- SECTION:FINAL_SUMMARY:END -->
