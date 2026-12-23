---
id: TASK-102
title: Trial selective corrections across self-contained lab directories
status: To Do
assignee: []
created_date: '2026-12-21T13:04:13Z'
updated_date: '2026-12-23T13:00:55Z'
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
- [ ] #1 Apply one correction to two lab directories in a single Git change and verify that unrelated edits and deliberate differences survive.
- [ ] #2 Check each lab independently against its own requirements and expected symptoms. Record both results.
- [ ] #3 Record the Git commands and their limitations. Use the trial results to explain which steps, if any, warrant automation.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
