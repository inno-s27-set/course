---
id: TASK-191.3
title: Trace indirect requirements and evaluate preparation in course order
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:01:38Z'
updated_date: '2026-12-25T09:28:41Z'
labels:
  - curriculum
dependencies:
  - TASK-191.2
references:
  - design/helpers/render_prerequisites.py
documentation:
  - doc-9
modified_files:
  - design/curriculum/coverage.ncl
  - design/curriculum/reviews/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/coverage.ncl
  - design/helpers/test_course_coverage.py
parent_task_id: TASK-191
ordinal: 122000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A later explanation can conceal an earlier indirect demand in an otherwise covered week.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every demand retains direct and transitive paths with source locations and cycle diagnostics
- [x] #2 Ordering respects exercise entry, operations, assigned reading deadlines and checks with uncertain timing
- [x] #3 Separate introduction and preparation judgements preserve unknowns, entry evidence and later gaps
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
1. Load weekly Nickel reviews alongside validated plans and exercises. Extend the contract for explicit evidence and timing.
2. Normalize events, trace each dependency path and judge earlier opportunities separately from introduction under doc-9.
3. Document the report API and verify ordering, uncertainty, paths and full course loading.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Loaded 11 validated plans. Checked checkpoint, items, tested_tools and guidance against actual checks. Kept the two evidence types separate and legacy introductions ambiguous. Eight focused tests passed.

Use design/curriculum/reviews/PLAN-NN.ncl and course_coverage.load_course(). Only explicit cumulative item boundaries justify absence. Scope matches entry expectations exactly. The partial order keeps sibling exercises, activity-wide links and unpositioned checks from establishing earlier preparation. Fixed the hypothetical probe reference to match EX-02 and tested it with the loader. All 10 focused tests, Nickel fixture export, ESLint, Prettier and scoped git diff --check passed. Default load produced 188 events and 169 demand paths. Verified all 13 checks against their loaded items, tested_tools and checkpoint fields.

Broad discovery ran 138 tests before the final focused additions. Three failures reproduced unchanged in an isolated archive of HEAD a7fc249 with pinned labs 706facf: test_plan_uses_current_teaching_records, test_lecture_and_nested_lab and test_reading_bindings_match_wiki_paths. Left these unrelated baseline issues untouched. No task checks skipped. No report outputs owned by this task.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the weekly Nickel review loader and report API with sourced paths, cycle diagnostics, partial ordering and independent introduction and preparation findings. Legacy exposure cannot establish explanation. Ten focused tests passed including real schedule and fixture loading. Three unrelated broad-suite failures reproduced on HEAD. Weekly content and generated reports remain separate tasks.
<!-- SECTION:FINAL_SUMMARY:END -->
