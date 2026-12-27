---
id: TASK-245
title: Identify unique evidence in all eleven weekly coverage reviews
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T13:35:07Z'
updated_date: '2026-12-27T13:42:49Z'
labels:
  - curriculum
dependencies: []
documentation:
  - doc-13
modified_files:
  - design/README.md
  - design/curriculum/reviews/inventory.md
ordinal: 155000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The loader tolerates missing reviews. Establish what would disappear before replacing the weekly files, using doc-9 and the scheduled Nickel occurrences from TASK-244.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every populated review field across PLAN-01 through PLAN-11 is accounted for as derived, uniquely authored, duplicated or unresolved, with a destination or reason for retirement.
- [x] #2 A reproducible baseline captures both reports, including evidence streams, prerequisite findings, weekly limits, revision prompts and source links.
- [x] #3 The inventory identifies missing contract fields and distinguishes repeated facts from distinct teaching actions involving the same item.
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
1. Export all eleven reviews and compare their fields and actions with the Nickel index and full schedule.
2. Document field ownership, ambiguous overlaps and missing contracts. Pin both generated reports and capture reproducible analysis details.
3. Verify the inventory against the exports and check both renderers for drift.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared the 75 indexed uses and the full 277 scheduled occurrences with 321 review additions. Four planned actions repeat, six matches cross streams and nine differ in role. Pinned the existing report blobs instead of copying generated pages. The local JSONL export preserves details that the reports omit. Verified all weekly rows and totals, links, Markdown formatting and whitespace. Ran both report drift checks and the Nickel parity test (56 subtests). Reproduced 598 events, 628 paths and 11 reviews and compared both pages byte for byte. Skipped the full suite because only documentation changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added and indexed the eleven-week field inventory and reproducible baseline at c02bcdb. Both reports match the pinned pages. The inventory records missing contracts, unresolved references and limits for TASK-246 through TASK-248. No evidence was moved or retired.
<!-- SECTION:FINAL_SUMMARY:END -->
