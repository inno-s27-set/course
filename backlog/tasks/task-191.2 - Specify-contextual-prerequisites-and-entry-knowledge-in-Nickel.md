---
id: TASK-191.2
title: Specify contextual prerequisites and entry knowledge in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:01:36Z'
updated_date: '2026-12-25T09:19:26Z'
labels:
  - curriculum
dependencies:
  - TASK-191.1
references:
  - design/contracts.ncl
documentation:
  - doc-9
modified_files:
  - design/curriculum/coverage.ncl
  - design/helpers/fixtures/coverage.ncl
  - design/model.md
parent_task_id: TASK-191
ordinal: 121000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Tool names alone cannot identify the knowledge a particular action requires.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Canonical references capture intrinsic dependencies and operation-specific requirements across all four item kinds
- [x] #2 Justified entry expectations are distinct from scoped diagnostic evidence and unverified assumptions
- [x] #3 Explicit reading assignments, review completeness, planned and authored evidence and unresolved items are representable with documented examples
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
1. Define a course review contract using registry identities and scoped operation references under doc-9.
2. Document evidence boundaries in the teaching model and supply an executable illustrative fixture.
3. Export the fixture, test invalid inputs and verify existing plan compatibility.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept review records separate from schedule ownership and reused registry membership across four kinds. Explicit unresolved targets preserve incomplete paths. The hypothetical fixture avoids asserting weekly findings. Nickel export passed, including a competency requirement variant. Eight negative cases rejected unknown IDs, missing or zero operation numbers, empty unresolved text, missing justification, blank diagnostic scope and invalid status or evidence. plans.py validated all 11 plans and git diff --check passed for model.md. No shared renderer inputs changed, so regeneration and the full renderer suite were skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a Nickel review contract and documented executable example for intrinsic and contextual requirements, entry claims, scoped observations, assumptions, assigned passages and review boundaries. Export, negative cases and weekly plan validation passed. Schedule resolution and transitive analysis remain with TASK-191.3.
<!-- SECTION:FINAL_SUMMARY:END -->
