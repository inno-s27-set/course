---
id: TASK-155
title: Remove duplicate operation examples from tool records
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T08:00:47Z'
updated_date: '2026-12-23T08:00:57Z'
labels: []
dependencies: []
references:
  - design/tools/tool.ncl
ordinal: 112000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Operation records already link to the tools they support. Repeating these associations in tool examples creates a second set of links to maintain.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Tool sources and generated pages retain lab setup without operation examples.
- [x] #2 The contract rejects the example field and the authoring guides reflect the change.
- [x] #3 All 42 existing operation-to-tool links remain valid.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Keep setup on tool pages and maintain tool links in operation records. Removing the examples also removes their command walkthroughs. Checked all 42 pairs against operation pages. All 114 design tests, generation checks and 11 weekly plan validations passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed examples from 31 tool sources and regenerated their pages. Updated the contract, renderer, tests and guides. All operation links remain valid. No outstanding work.
<!-- SECTION:FINAL_SUMMARY:END -->
