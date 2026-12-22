---
id: TASK-100
title: Move Lecture Polls into the private lab-base submodule
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T13:03:57Z'
updated_date: '2026-12-22T10:37:43Z'
labels: []
dependencies: []
references:
  - design/delivery/lab-lifecycle.md
  - design/course-decisions/cdr/CDR-009.md
  - .gitmodules
modified_files:
  - .gitignore
  - .gitmodules
  - labs/base
  - labs/README.md
  - lecture-polls
  - design/README.md
  - design/assessment/grading.md
  - design/checks.md
  - design/course-decisions/cdr/CDR-002.md
ordinal: 61000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CDR-009 places the working application and instructor variants in one repository. Maintaining a separate lecture-polls submodule would leave two competing baselines.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Private inno-s27-set/lab-base preserves the Lecture Polls history and its working main passes the existing application checks.
- [x] #2 Course pins labs/base with update = none and removes the separate lecture-polls submodule. Active paths and tooling use the new location.
- [x] #3 A fresh course clone works without private access. An instructor can initialize the pinned checkout using labs/README.md.
- [x] #4 Course ignores labs/variants/ and labs/published/ so local worktrees and clones never require extra submodules.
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
1. Compare private main with the existing pin and identify available application checks.
2. Move the submodule to labs/base, opt out of automatic updates, and document instructor setup and ignored workspaces.
3. Test a fresh recursive clone and explicit pinned initialization, then record evidence and any missing application checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Verified GitHub reports lab-base as private. Its only branch main and the old gitlink share c9abcab and all four commits. Both contain only a specification, so there are no existing application checks to run. Kept public QR-001 references pinned to historical revisions for student access. A credential-free recursive clone initially failed because meetings is private, so it now also requires explicit checkout. Retested a temporary course snapshot with an empty HOME and prompts disabled. Public submodules initialized, all three private paths were skipped, and the labs README command then fetched the exact private pin with instructor access. Files created under variants and published left the clone clean. git diff --cached --check passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved the course pin to private labs/base at c9abcab, preserving all four commits. Verified credential-free recursive cloning, explicit instructor checkout and ignored lab workspaces. Made private meetings opt-in to allow the recursive clone. The baseline contains only the specification. Zero application checks exist, which the user accepted for this migration. Runtime behavior remains unverified.
<!-- SECTION:FINAL_SUMMARY:END -->

## Questions & answers

<!-- SECTION:QUESTIONS:BEGIN -->
### Q1

Asked 2026-12-22T10:36:22Z by @codex

> Where is the runnable Lecture Polls implementation and its check suite, or should a new pilot be built? Both repositories end at the specification in c9abcab.

Answered 2026-12-22T10:37:43Z by @codex

> The user confirmed that zero existing checks satisfies the migration criterion. No new pilot is required for this task.
<!-- SECTION:QUESTIONS:END -->
