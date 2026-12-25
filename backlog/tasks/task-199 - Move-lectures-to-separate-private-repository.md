---
id: TASK-199
title: Move lectures to separate private repository
status: Done
assignee: []
created_date: '2026-12-25T18:42:40Z'
updated_date: '2026-12-25T18:48:03Z'
labels: []
dependencies: []
references:
  - lectures/README.md
  - design/labs/lifecycle.md
modified_files:
  - .gitmodules
  - README.md
  - flake.nix
  - design/AGENTS.md
  - design/course-decisions/README.md
  - design/course-decisions/cdr/CDR-011.md
  - lectures
ordinal: 145000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lectures currently live in the public course repo at lectures/, where future slides, instructor notes and unreleased material would be visible to students before their week. Move them to a new private inno-s27-set/lectures repo, pinned in course as a lectures/ submodule like labs (CDR-010), so instructors (assumed to always have access) keep working with unchanged relative Nickel imports while a regular course clone skips it. Preserve lecture history in the new repo via subtree split; do not rewrite public course history. Record a steady-release procedure: publish each student PDF (without instructor notes) only when its week is taught.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Private inno-s27-set/lectures repo exists with lectures history subtree-split from course and its tree at repo root
- [x] #2 Course pins lectures/ as a submodule with update=none pointing at the private repo; regular clone skips it and instructor init checks out the pin
- [x] #3 design/plans plan.ncl imports and lecture builds still validate with the submodule initialized (plans.py and lecture-07 build)
- [x] #4 Course docs state mental model: private source, instructor checkout command, and per-week student PDF release procedure; root README no longer links into private tree as public content
- [x] #5 No course history rewrite: pre-move commits unchanged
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
1. Subtree-split lectures/ from HEAD into a new branch; verify root tree equals lectures/ tree.
2. Create private inno-s27-set/lectures on GitHub and push the split as main.
3. In course: remove lectures/ files, add lectures as submodule (update=none) pinned at the pushed commit, init it explicitly, verify imports/build.
4. Add CDR-011 (private lectures repo + steady per-week student-PDF release) and index it; update course README, design/AGENTS.md wording as needed, lectures README (now in private repo: instructor checkout + release procedure), flake excludes if needed.
5. Regenerate affected design outputs, run plans.py + relevant helper tests, search for stale public links; commit course changes (not pushing unless needed for submodule? pin must be reachable from private remote).
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Created private inno-s27-set/lectures; subtree-split lectures/ from course HEAD 5f49147 (split 40e0468, tree identical 305211d), pushed, added README commit 3142896 documenting instructor checkout and steady per-week student-PDF release. Course: removed lectures/ files, added lectures submodule (update=none) pinned at 3142896, added CDR-011, updated root README/design AGENTS/flake excludes. No course history rewrite.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved lectures to private inno-s27-set/lectures (subtree-split history, pin 3142896 in course as lectures/ submodule with update=none, mirroring labs/CDR-010). Added CDR-011 and steady-release procedure: per week, publish only the student PDF (no instructor notes) as lecture-NN/vN GitHub release on public course, recording lectures+course commits. Verified: split tree identical to former lectures/ tree; submodule deinit/plain-update skips and --init --checkout restores pin; nickel export lecture-01 OK; lecture-07 build.sh OK (PDFs byte-identical); plans.py validates 11 plans; test_plans 38, test_registry 10, test_tools 10, test_problems 4, test_readiness 7 pass; renderer --check pass for scope/prerequisites/coverage/revision/tools/briefs/readiness/registry; nix fmt on edited files 0 changed. Limitation: old lecture prototypes remain in pre-move public course history (no rewrite, by decision); no lecture release created yet — first release is when its week is taught.
<!-- SECTION:FINAL_SUMMARY:END -->
