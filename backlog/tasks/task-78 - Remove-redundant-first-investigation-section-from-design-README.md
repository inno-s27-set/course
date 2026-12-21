---
id: TASK-78
title: Remove redundant first-investigation section from design README
status: Done
assignee: []
created_date: '2026-12-21T08:39:30Z'
updated_date: '2026-12-21T08:40:28Z'
labels: []
dependencies: []
references:
  - design/README.md
  - design/checks.md
  - design/assessment/grading.md
modified_files:
  - design/README.md
  - design/checks.md
  - design/assessment/grading.md
type: docs
ordinal: 39000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The First investigation section in design/README.md duplicates the canonical Lecture Polls QR-001 pilot, the Lecture 1 opening demonstration in design/curriculum/weeks.md, and the revisit gate in CDR-002, without adding new content beyond framing. The README already links to CDR-002 and checks.md, which reach those sources, so keeping the section and its anchor maintains a second copy and navigation path to update.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/README.md contains no First investigation section and no replacement pointer to it
- [x] #2 design/checks.md changed-vote link points directly to Lecture Polls QR-001 QRT-01 instead of the removed README anchor
- [x] #3 design/assessment/grading.md changed-vote exercise reference points directly to QR-001 instead of the removed README anchor
- [x] #4 No repository links to #first-investigation--trace-a-changed-vote remain
- [x] #5 git diff --check passes for the changed files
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
1. Remove the First investigation section from design/README.md with no replacement pointer
2. Repoint the changed-vote links in design/checks.md and design/assessment/grading.md directly to Lecture Polls QR-001 QRT-01
3. Search for remaining links to the removed anchor and run git diff --check
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed the First investigation section from design/README.md with no replacement pointer, repointed checks.md and grading.md changed-vote links to Lecture Polls QR-001, verified no remaining anchor links outside the TASK-78 acceptance text, scoped git diff --check passed, and all three renderer drift checks plus 35 design tests passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed the duplicate First investigation section from design/README.md with no replacement pointer, because the content is canonical in Lecture Polls QR-001, the Lecture 1 and Week 7 material in curriculum/weeks.md, and the CDR-002 revisit gate, and the README already links to CDR-002 and checks.md. Repointed the changed-vote links in design/checks.md and design/assessment/grading.md directly to QR-001. Verified scoped git diff --check, no remaining markdown links to the removed anchor, all three renderer drift checks, and 35 design tests passing. No generated outputs are affected and no follow-ups are needed.
<!-- SECTION:FINAL_SUMMARY:END -->
