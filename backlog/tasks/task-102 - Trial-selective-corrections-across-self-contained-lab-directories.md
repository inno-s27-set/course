---
id: TASK-102
title: Trial selective corrections across self-contained lab directories
status: To Do
assignee: []
created_date: '2026-12-21T13:04:13Z'
updated_date: '2026-12-22T23:51:06Z'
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
Evaluate plain Git for copying a correction between independent directories in the private labs repository. Each lab owns its copy and may diverge.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Compare a student export with a pinned published clone and detect an intentional difference. Explain missing publication data.
- [ ] #2 Record commands, limitations and a recommendation on automation.
- [ ] #3 Apply a clarification to two lab directories in one change. Preserve unrelated edits and deliberate differences, and check each lab independently.
- [ ] #4 Compare corresponding files at two pinned revisions without requiring a shared file or baseline.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
