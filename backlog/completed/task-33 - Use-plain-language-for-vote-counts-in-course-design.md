---
id: TASK-33
title: Use plain language for vote counts in course design
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T17:32:52Z'
updated_date: '2026-12-20T17:33:08Z'
labels: []
dependencies: []
type: docs
ordinal: 33000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students unfamiliar with “tally” have to learn an extra English term to follow the poll examples.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Design documents distinguish vote counts from the process of counting votes without using “tally”.
- [x] #2 Python examples use count_votes and the worked example link resolves.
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
Use vote counts for results and describe how the code counts votes for the process. This keeps the distinction clear in debugging examples. Verified the worked example anchor, Python names and terminology across design/. Both renderer checks and six tests passed. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Updated 17 design documents and aligned the Python examples with the wording students read. The changes are confined to design documentation. No follow-up needed.
<!-- SECTION:FINAL_SUMMARY:END -->
