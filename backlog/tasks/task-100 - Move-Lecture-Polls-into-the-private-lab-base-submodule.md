---
id: TASK-100
title: Move Lecture Polls into the private lab-base submodule
status: To Do
assignee: []
created_date: '2026-12-21T13:03:57Z'
labels: []
dependencies: []
references:
  - design/delivery/lab-lifecycle.md
  - design/course-decisions/cdr/CDR-009.md
  - .gitmodules
ordinal: 61000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CDR-009 places the working application and instructor variants in one repository. Maintaining a separate lecture-polls submodule would leave two competing baselines.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Private inno-s27-set/lab-base preserves the Lecture Polls history and its working main passes the existing application checks.
- [ ] #2 Course pins labs/base with update = none and removes the separate lecture-polls submodule. Active paths and tooling use the new location.
- [ ] #3 A fresh course clone works without private access. An instructor can initialize the pinned checkout using labs/README.md.
- [ ] #4 Course ignores labs/variants/ and labs/published/ so local worktrees and clones never require extra submodules.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
