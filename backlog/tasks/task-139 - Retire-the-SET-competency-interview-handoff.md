---
id: TASK-139
title: Retire the SET competency interview handoff
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T17:33:18Z'
updated_date: '2026-12-22T17:33:59Z'
labels: []
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/assumptions/asm/ASM-001.md
  - design/competencies/README.md
  - design/design-handoff.md
type: docs
ordinal: 100000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The interview directs readers to reopen settled decisions. Preserve the instructor estimates and curriculum rationale where readers use them.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 ASM-001 preserves the dated, unverified estimates for all six areas.
- [x] #2 Current guides retain the curriculum rationale and replace live links to the retired interview.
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
Move the estimates to ASM-001, preserve SWP rationale in the competency guide, remove the interview and check links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved all six areas to ASM-001 with the interview date and unverified status. Kept SWP responsibility in the competency guide. Historical task file lists remain intact. Verified 122 local links including anchors, checked for stale references and ran git diff --check on design. No renderer inputs changed, so generation tests were skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed the superseded interview and redirected readers to current guidance. Link and whitespace checks passed. Incoming proficiency remains unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
