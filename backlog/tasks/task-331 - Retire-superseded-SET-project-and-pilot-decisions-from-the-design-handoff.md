---
id: TASK-331
title: Retire superseded SET project and pilot decisions from the design handoff
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T15:29:52Z'
updated_date: '2026-12-31T15:31:02Z'
labels: []
dependencies: []
modified_files:
  - design/handoff.md
ordinal: 166000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The interview handoff repeats course decisions and directs readers toward an obsolete project and counting pilot.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Link to current CDRs and preserve access to historical decisions without repeating them.
- [x] #2 Keep Q179, unresolved assessment issues and distinct interview decisions accessible with working local links.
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
Pin the original interview, trim CDR overlap and superseded material, then verify references and retained questions.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept original question numbers and pinned the full interview in Git history so retired instructions remain traceable. Preserved deployment timing and assessment details outside CDR scope.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Replaced duplicated decisions with CDR links and retired the recorded project and submission-counting pilot. Verified Q179 unchanged, local links and anchors, pinned Git source, ESLint and git diff --check. No generated inputs changed, so skipped renderer and application tests. Q179 remains open.
<!-- SECTION:FINAL_SUMMARY:END -->
