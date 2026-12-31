---
id: TASK-326
title: Keep curriculum, assumption and practice evidence targets as records
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T14:17:30Z'
updated_date: '2026-12-31T14:46:06Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - design/curriculum/coverage-types.ncl
documentation:
  - doc-30
modified_files:
  - design/assumptions/coverage.ncl
  - design/catalog-contracts.ncl
  - design/contracts.ncl
  - design/curriculum/competencies.ncl
  - design/curriculum/coverage-types.ncl
  - design/curriculum/knowledge-contract.ncl
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/knowledge.ncl
  - design/curriculum/prerequisites.ncl
  - design/curriculum/swp-evidence.ncl
  - design/helpers/fixtures/coverage.ncl
  - design/helpers/fixtures/knowledge.ncl
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_reference_exports.py
  - design/model.md
  - design/plans/plan/PLAN-02/plan.ncl
ordinal: 161000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Curriculum decisions and evidence discard registry metadata before checking prerequisites and coverage. The competency shorthand also converts the whole registry to IDs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Knowledge decisions, competency prerequisites, assumption coverage, SWP evidence and PLAN-02 practice evidence use records for resolved targets through validation.
- [x] #2 Unknown targets fail and explicit unresolved prerequisites remain visible. Tests preserve coverage, progression and both explorer datasets.
- [x] #3 The knowledge and prerequisite examples in design/model.md use the migrated syntax.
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
1. Apply canonical course target contracts to decisions, prerequisites, assumptions and evidence. Keep unresolved cases and adapt the wiki’s current ID-based prerequisite interface at its import boundary.
2. Restrict ID selection to exported relationships, index keys and joins. Migrate fixtures and model examples.
3. Verify retained metadata, rejected unknown targets, coverage and progression, and compare instructor and student explorer snapshots to their baselines.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Use shared canonical record contracts for all resolved curriculum and evidence targets. Keep explicit unresolved entries separate. Select IDs when joining the knowledge index, forming gap keys or exporting to consumers. The wiki still supplies prerequisite IDs, so prerequisites.ncl adapts them at the boundary until TASK-329.

111 targeted tests and 392 subtests passed, including invalid references, unresolved demands, coverage, progression and both explorer exports. Instructor and student snapshots match the pre-migration baselines byte for byte. Scope and preparation drift checks, Nickel formatting, project ESLint and Prettier, and git diff --check passed. Full browser tests and unrelated renderers were outside this verification.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated knowledge, competency prerequisites, assumptions, Software Project evidence and PLAN-02 practice evidence to records and revised the model examples. Metadata survives validation while existing exported IDs and generated views remain stable. TASK-329 can remove the temporary wiki ID adapter.
<!-- SECTION:FINAL_SUMMARY:END -->
