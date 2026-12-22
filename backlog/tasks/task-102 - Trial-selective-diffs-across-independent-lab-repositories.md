---
id: TASK-102
title: Trial selective diffs across independent lab repositories
status: To Do
assignee: []
created_date: '2026-12-21T13:04:13Z'
updated_date: '2026-12-22T11:35:46Z'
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
Evaluate plain Git for sharing small corrections. Consider just only if repeated commands warrant it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Propagate a requirement clarification to two labs with git diff and git apply --check. Detect conflicts and preserve local edits and deliberate differences.
- [ ] #2 Compare a student export with a pinned published clone and detect an intentional difference. Explain missing publication data.
- [ ] #3 Record commands, limitations and a recommendation on automation.
- [ ] #4 Document how to compare declared shared paths directly between two unrelated pinned lab clones.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
