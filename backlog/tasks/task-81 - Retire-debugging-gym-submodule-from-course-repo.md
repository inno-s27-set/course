---
id: TASK-81
title: Retire debugging-gym submodule from course repo
status: Done
assignee: []
created_date: '2026-12-21T08:53:23Z'
updated_date: '2026-12-21T08:53:43Z'
labels: []
dependencies: []
modified_files:
  - .gitmodules
  - debugging-gym
ordinal: 42000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-79 retired Debugging Gym from SET design documents and Lecture Polls is the selected pilot (CDR-002), but the course repo still vendors the debugging-gym repository as a submodule, so clones keep fetching a retired product checkout. Remove the submodule from this repo while preserving its history: the committed gym content already matches origin/main, and the one dirty file (TODO.md) is committed and pushed to the gym remote first. The GitHub repository itself is kept; only the vendored pointer in course is retired. Historical Backlog records mentioning Debugging Gym stay untouched, consistent with TASK-79.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 debugging-gym TODO.md edits are committed and pushed to gym origin/main before removal, so no local-only content is lost
- [x] #2 .gitmodules has no debugging-gym section and the gitlink is removed from the index and working tree
- [x] #3 git submodule status lists only the remaining submodules and git status shows no debugging-gym entry
- [x] #4 No live tracked references to the debugging-gym path remain outside historical Backlog records
- [x] #5 Pre-existing unrelated working-tree changes (syllabus.md, lab-vms/meetings pointers, untracked TODO.md and external/) are left unstaged and untouched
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
1. Confirm gym TODO.md committed and pushed (user did this: 467c2a7 on origin/main, clean tree)
2. git submodule deinit -f debugging-gym, then git rm -f debugging-gym; remove .git/modules/debugging-gym and any leftover config section
3. Verify .gitmodules, index, submodule status, and tracked-reference grep; leave unrelated dirty files unstaged
4. Commit only .gitmodules, the gitlink deletion, and TASK-81 records
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Gym TODO.md was committed and pushed by the user as 467c2a7 chore(todo): update (clean tree, HEAD == origin/main) before removal, so no local-only gym content was lost. Removed the submodule with git submodule deinit -f + git rm -f, deleted .git/modules/debugging-gym; .git/config has no submodule.debugging-gym section. The GitHub repo inno-s27-set/debugging-gym is kept; only the vendored pointer in course is retired, so existing https links from other repos (lecture-polls TASK-1) still resolve. Cross-repo relative reference in lab-vms TASK-17 (../debugging-gym/...) is in that submodule repo and left as a follow-up there. Verified: git grep outside backlog/ finds no debugging-gym/debugging gym/debug_gym references; git submodule status lists lab-vms, lecture-polls, meetings, private only; staged diff is exactly .gitmodules (-3 lines) and the gitlink deletion; syllabus.md, lab-vms/meetings pointers, and untracked TODO.md/external/ remain unstaged and untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired the debugging-gym submodule from the course repo: removed its .gitmodules section and gitlink via git submodule deinit -f + git rm -f, and cleaned .git/modules/debugging-gym and the local config section. The gym TODO.md edits were committed and pushed first (467c2a7 on origin/main), so retiring loses no local-only content; the GitHub repository itself remains available. TASK-79 had already removed Debugging Gym from design/; historical Backlog records were left untouched. Verified with git grep (no live references outside backlog/), git submodule status (4 submodules remain), and staged-diff review limited to .gitmodules and the deletion. Follow-up outside this repo: lab-vms TASK-17 still references ../debugging-gym/ relatively. Course changes committed separately; pre-existing unrelated working-tree changes (syllabus.md, lab-vms/meetings pointers, untracked TODO.md/external/) were not included.
<!-- SECTION:FINAL_SUMMARY:END -->
