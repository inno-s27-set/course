---
id: TASK-105
title: Pin the public wiki as an instructor course submodule
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:20:38Z'
updated_date: '2026-12-21T20:31:41Z'
labels: []
dependencies:
  - TASK-104
references:
  - .gitmodules
  - design/delivery/reference.md
documentation:
  - doc-2
modified_files:
  - .gitmodules
  - wiki
  - design/delivery/reference.md
ordinal: 66000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to reproduce the documentation reviewed with a course revision while the public wiki continues to evolve.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The course tracks inno-s27-set/wiki at wiki/ via public HTTPS.
- [x] #2 A fresh clone can initialize only the wiki at the recorded commit without private credentials.
- [x] #3 Instructor instructions cover contributing changes and advancing the pin. An older course checkout still resolves its original wiki revision after an update.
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
1. Add wiki/ via HTTPS at the reviewed TASK-104 commit.
2. Update instructor reference guidance for selective checkout, wiki contributions and reviewed pin updates.
3. Test anonymous initialization from a fresh local course clone and simulate advancing and restoring the pin in disposable repositories.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Pinned the public HTTPS wiki at the TASK-104 revision 41732ac9a9aa0067c6a5aa05ea519e839871cb4d. A Git submodule preserves the reviewed revision without copying pages. Instructors must update it explicitly after changing course revisions. Documented the public contribution and review process in design/delivery/reference.md.

Applied the staged submodule diff to a disposable course clone and cloned that revision afresh. With an empty HOME, system Git config disabled, no credential helper and no prompts, Git fetched exactly 41732ac from GitHub. All four other submodules remained uninitialized. Simulated a merged wiki change in a local mirror, advanced the test pin to 06aed90, restored 41732ac from the older course revision and switched forward successfully. Task-scoped whitespace checks passed. A repository-wide check flagged existing whitespace at syllabus.md line 208. No generated files affected.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the public wiki submodule and instructor guidance. Verified anonymous selective initialization and reversible pin updates in disposable clones. The public wiki was unchanged. The student lab pilot remains in TASK-106.
<!-- SECTION:FINAL_SUMMARY:END -->
