---
id: TASK-269
title: Simplify weekly plans and move instructor guidance to its sources
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T23:27:25Z'
updated_date: '2026-12-28T05:17:05Z'
labels:
  - curriculum
  - nickel
dependencies: []
references:
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-01/plan.ncl
documentation:
  - doc-18
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
PLAN-01 repeats scheduled timings and mixes weekly targets with lecture prompts, staff preparation and assessment rules. Apply the ownership rules in doc-18 across all eleven plans so authors can update each fact once and instructors can still find the guidance from the weekly overview.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All eleven plans and the plan contract retire the 13 fields listed in doc-18. Week and plan IDs identify each week without requiring a title, including the lecture-free defense.
- [x] #2 Week dependencies (requires), keys, status, structured assumptions, learning targets and schedule links are preserved. Expected scope includes the former depth limits.
- [x] #3 Unique prompts, materials, guidance, delivery constraints, references and assessment rules remain accessible from the relevant teaching, delivery or assessment sources without duplicate timings.
- [x] #4 Tool and readiness reports use activity-owned staff requirements, distinguish unknown from empty and preserve Week 1 GitHub and Docker requirements separately from student targets.
- [x] #5 Regression checks verify prerequisite links and curriculum coverage including central SWP evidence. Affected generated views and authoring guidance are current and links resolve.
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
1. Capture schedule and coverage baselines. Migrate plan fields to outcome scope, lecture prompts and course instructor guidance for the scheduled labs, delivery and assessments.
2. Update contracts, validation, reports and authoring guidance while preserving prerequisites and separate staff supply data.
3. Regenerate views, compare evidence and run regression, drift and link checks.

4. Review the staged migration against the original plans, repair omissions and verify generated links, coverage and staff supply with regression tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
All eleven plans keep their explicit dependencies, keys, statuses, learning targets and schedules. Former depth limits now extend expected scope. The course pins lectures 8864468, where sessions own the three prompts and the Week 7 deck reads the lecture question. Lab and assessment submodule pins are unchanged. Course lab guides import delivery and assessment guidance and declare staff tools independently by activity ID. The initial assignments reflect the previous weekly inventory and recorded activity use. They remain separate from future student tool mappings.

Review fixed incomplete exercise schedules being treated as fully provisioned, retained guidance when activities are still absent, and added diagnostics for missing lecture sources and invalid instructor Markdown paths. Regression tests verify every prerequisite link, central project citations, partial supply and instructor review invalidation. Comparison with the pre-migration baseline matched 546 events including 16 Software Project events, and all eleven original scopes plus their limits.

The full suite started before the review edits passed 395 tests and 520 subtests. Focused runs after edits passed, including six new cases. All 11 plans validated. Wiki, registry, record, weekly report, quiz and lab README drift checks passed. Both Week 7 PDF variants compiled. Checked 5,900 local links and fragments in affected pages with no failures. External URLs were not tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Completed the eleven-week migration and retired all 13 weekly fields. Guidance remains available on incomplete schedules, and missing staff declarations stay visible alongside known tools. Verified prerequisite links, all 546 coverage events and 16 central project citations. Week 1 retains GitHub and Docker as staff requirements. Staff inventories remain unknown for weeks without declarations.
<!-- SECTION:FINAL_SUMMARY:END -->
