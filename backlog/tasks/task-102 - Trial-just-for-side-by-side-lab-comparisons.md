---
id: TASK-102
title: Trial just for side-by-side lab comparisons
status: To Do
assignee: []
created_date: '2026-12-21T13:04:13Z'
labels: []
dependencies:
  - TASK-101
references:
  - design/delivery/lab-lifecycle.md
  - flake.nix
type: spike
ordinal: 63000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to inspect working branches, pinned versions and student exports together. Evaluate whether just makes those comparisons easier before adopting it. TASK-91 covers the separate release rehearsal.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The course development shell and labs/README.md let an instructor discover and run the trial recipes from a fresh checkout.
- [ ] #2 Demonstrate two simultaneous labs/variants/lab-NN worktrees, comparison of pinned versions and inspection of a branch against its recorded baseline.
- [ ] #3 Compare a student-facing export with the pinned clone under labs/published/lab-NN and detect an intentional difference. A local fixture suffices without publication.
- [ ] #4 Repeated runs preserve local edits and the course submodule pin. Missing publication data produces a clear message.
- [ ] #5 Record the commands tested, observed limitations and a recommendation on adopting just.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
