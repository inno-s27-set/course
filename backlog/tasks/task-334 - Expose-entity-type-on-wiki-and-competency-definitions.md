---
id: TASK-334
title: Expose entity-type on wiki and competency definitions
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T15:54:22Z'
updated_date: '2026-12-31T16:10:57Z'
labels:
  - nickel
dependencies: []
references:
  - design/catalog-contracts.ncl
documentation:
  - doc-31
  - doc-30
modified_files:
  - wiki/contracts.ncl
  - wiki/build.py
  - design/competencies/competency.ncl
  - design/helpers/tests/test_registry.py
  - design/model.md
ordinal: 169000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Registry consumers currently rely on different conventions for wiki terms, competencies and levels. The same definition should be identifiable through its owning contract and the registry.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Topic, concept, principle, tool, example, competency, indicator level and independently keyed indicator definitions receive enforced defaults documented in the type mapping.
- [x] #2 Tests cover conflicting tags and consistent types through direct and registry access without hand-edited tags or changes to kind, IDs or keys.
- [x] #3 Registry regeneration works with a stale index. Compact relationship exports, reciprocal wiki links and generated pages retain their existing behavior.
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
1. Capture the full registry export for comparison.
2. Add contract defaults and conflict checks for wiki and competency definitions and document their mapping.
3. Verify direct and registry exports, compact links, stale-index regeneration and generated pages with focused tests and drift checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Wiki terms derive their tag from the existing kind. Topic discovery ignores the new metadata while still rejecting unexpected groups. Competencies merge only the generated IDs because replacing the nested records with std.record.update dropped the contract checks on subsequent merges. New conflict tests exposed that behavior for competencies and keyed indicators.

The full course registry matched the previous export after removing 654 entity-type fields across eight types. All 57 registry, competency record and wiki tests plus 125 subtests passed, including stale-index recovery and reciprocal links. Wiki, competency, registry and scope drift checks passed. The coordinator verified both explorer builds and byte-identical exports and will run the full suite after the series.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added and documented enforced entity types for wiki definitions, competencies, indicators and levels. Direct and registry access agree. Existing IDs, keys, kinds, compact links and generated pages are preserved. All focused checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
