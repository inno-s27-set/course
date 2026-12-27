---
id: TASK-240
title: Define SET knowledge expectations for concepts and principles
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T10:21:27Z'
updated_date: '2026-12-27T11:17:11Z'
labels:
  - curriculum
dependencies: []
references:
  - design/model.md
  - design/curriculum/coverage.ncl
  - design/curriculum/expectations.md
  - design/registry.ncl
documentation:
  - doc-12
  - doc-10
modified_files:
  - design/README.md
  - design/model.md
  - design/curriculum/knowledge.ncl
  - design/curriculum/knowledge-contract.ncl
  - design/helpers/fixtures/knowledge.ncl
  - design/helpers/tests/test_knowledge.py
ordinal: 163000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An instructor needs to state what students should retain even when a planned exercise disappears. Course authors also need to distinguish a term they have yet to review from one they deliberately use only as background. Keep these judgments in SET, using the shared wiki definitions and the existing competency expectations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 SET authors can select one or more expected performances by canonical concept or principle ID, leave the decision open or record a deliberate exclusion without enumerating the entire wiki.
- [x] #2 Guidance defines Recognize, Recall, Explain and Apply with observable examples for concepts and principles, including how supplied information affects recall and how to record multiple actions.
- [x] #3 Validation covers unknown IDs, unsupported performances, contradictory decisions and duplicate expectations. Existing indicator expectations remain authoritative and wiki records stay course independent.
- [x] #4 A documented example retains the same authored expectation when practice is removed or a harder check is added. No composite outcome ID or description is required.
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
1. Add a sparse SET decision list and a Nickel contract using the existing concept and principle registry.
2. Document the four performances and a hypothetical storage example in the model.
3. Exercise valid and invalid decisions through the course exporter and check existing projections.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Each row pairs one registry ID with a single decision. A list preserves duplicate rows for validation before Nickel can merge them. Omissions remain open and explicit pending or excluded decisions survive export. Multiple actions share one row and imply no hierarchy. The live list starts empty so the hypothetical storage targets do not silently become course policy. No shared wiki or proficiency inputs changed.

Verified both Nickel exports and the worked example. The full pytest suite passed (244 tests and 260 subtests), including rejection of invalid IDs, unsupported actions, duplicates and contradictions. All 11 plans validated. Wiki, registry, competency, coverage and scope drift checks, Markdown ESLint and Prettier, and git diff --check passed. Skipped unrelated renderers because no shared inputs or generated outputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added validated SET knowledge decisions, author guidance and a tested storage example. The Explain target stands when practice disappears or a check also demands Apply. All 244 tests passed. TASK-241 and TASK-242 cover occurrence mapping and comparison. Live pilot choices remain open for TASK-243.
<!-- SECTION:FINAL_SUMMARY:END -->
