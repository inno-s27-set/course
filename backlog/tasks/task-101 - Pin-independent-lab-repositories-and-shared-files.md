---
id: TASK-101
title: Pin independent lab repositories and shared files
status: To Do
assignee: []
created_date: '2026-12-21T13:04:12Z'
updated_date: '2026-12-22T11:35:45Z'
labels: []
dependencies:
  - TASK-100
references:
  - design/delivery/lab-lifecycle.md
  - design/software-variants/README.md
ordinal: 62000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Pin each independent lab directly. Reuse the existing private Lecture Polls repository for lab-07. Record shared paths by participating labs so any lab can originate a correction.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Map each prepared SV-NNN to lab-NN, its repository and full tested SHA. Record groups of labs and paths expected to match without requiring a baseline repository.
- [ ] #2 Retain each published source and destination revision for corrections. Unpublished labs need no tag or destination.
- [ ] #3 Detect mismatched weeks, missing commits and drift in declared files. Restore two earlier pins after both repositories advance without assuming shared ancestry.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
