---
id: TASK-232
title: Derive stable IDs for competency indicators and proficiency levels
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T18:10:32Z'
updated_date: '2026-12-26T18:19:04Z'
labels:
  - curriculum
dependencies: []
references:
  - design/competencies/competency.ncl
  - design/registry.ncl
documentation:
  - doc-10
  - doc-11
modified_files:
  - design/competencies/competency.ncl
  - design/helpers/README.md
  - design/helpers/tests/test_competency_records.py
  - design/helpers/tests/test_registry.py
ordinal: 155000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-225 made indicators addressable by key. After Nickel evaluation, a selected level retains only performance and evidence, so consumers cannot identify its owning indicator or competency.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every indicator and level has a unique derived ID such as IND@CMP:inspect-stored-state//compare-rows and LVL@CMP:inspect-stored-state//compare-rows/intermediate. Reordering or editing prose preserves IDs.
- [x] #2 Authors can select a level ID by competency, indicator and level keys in Nickel without typing the ID. Existing competency IDs and descriptor access remain valid.
- [x] #3 Tests round-trip references to their definitions and reject unknown or mismatched keys, including repeated indicator keys across competencies.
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
1. Derive IDs after validating authored competency fields so direct imports and registry selections agree.
2. Document nested selection and test catalogue identities, stability, repeated keys and invalid paths.
3. Regenerate design outputs and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The competency contract derives IDs from the existing CMP ID and nested field names. This keeps direct imports and registry selections identical without a parallel registry. The renderer reapplies the contract, so the input schema allows existing IDs and Nickel merges them with derived values to reject conflicts. Renaming keys changes references. Prose and display order are independent.

Verified 64 indicator and 192 level IDs are unique across 20 competencies. Nickel language server definition requests before and after the change resolved the same competency, indicator and level locations. All 230 tests and 233 subtests passed. Wiki, weekly plans, design regeneration and drift checks, lab README checks and git diff --check passed. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Derived indicator and level IDs in the shared contract and documented registry selection. Tests cover reference round trips, invalid paths and conflicting IDs, local key reuse, and stability after editing prose or order. Generated outputs stayed current. Outcomes, operations and checks remain separate tasks 233–235.
<!-- SECTION:FINAL_SUMMARY:END -->
