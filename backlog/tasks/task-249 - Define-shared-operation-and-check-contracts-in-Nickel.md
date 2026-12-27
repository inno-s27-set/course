---
id: TASK-249
title: Define shared operation and check contracts in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T16:47:48Z'
updated_date: '2026-12-27T17:27:17Z'
labels:
  - design
  - assessment
dependencies: []
references:
  - design/contracts.ncl
documentation:
  - doc-14
ordinal: 159000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Checks currently mix free-text formats, ID maps and duplicate curriculum links. Give every owner a common way to express one valid solution and its acceptance criteria.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Contract fixtures validate the doc-14 formats, overall expected criteria, multiline prompts, private TA fields and stable ordered check and operation identities.
- [x] #2 Activity and check operations accept registry-based knowledge records, competencies, requires and tools. Invalid references, duplicate resolved items, invalid or repeated actions and incomplete orders fail.
- [x] #3 Fixtures cover standalone software requirements and exercise inheritance. Delete teaching-evidence across all course sources, contracts and fixtures without redistributing its contents. Course exports still evaluate.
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
1. Remove teaching-evidence from sources, validation, fixtures and consumers while keeping unrelated evidence.
2. Add operation-based check and activity contracts alongside legacy inputs and test ordering, identities, references and software ownership.
3. Evaluate course exports, regenerate affected reviews and run tests across the checkouts.

4. Reproduce and fix registry membership and owner identity gaps, then verify fixtures and course exports.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Added shared operation fields and ordered check solutions. Direct registry records resolve to typed IDs before duplicate checks. This avoids a circular import during registry generation. Existing string-kind checks and knowledge maps stay readable for tasks 250–254. Exercise checks inherit software capabilities. Standalone checks can specify one software field. Removed the annotation source and consumer without moving entries. Compared all 366 remaining course events before and after consumer cleanup and found no changes. Labs d29807f and lectures d4463dc are local commits.

Review caught well-formed unknown IDs, activity operations accepting check IDs, and missing or mismatched scope types. The registry renderer now generates registry-ids.ncl for membership checks. Retain this file for now to keep operation validation independent of competency imports. Added regression tests for registry drift, scheduling and ownership. Restored single-line activity actions and results to match Python validation.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added ordered operation-based checks and registry validation, removed teaching-evidence without backfilling, and regenerated reviews. Verified all 11 weekly plans, wiki, design renderers, lab README checks, and 311 tests with 324 subtests across three pytest runs. The initial suite encountered a transient invalid generated index. The rerun passed with an unchanged verified index. Legacy input support remains for tasks 250–254. Labs and lectures pins refer to local commits.
<!-- SECTION:FINAL_SUMMARY:END -->
