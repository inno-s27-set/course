---
id: TASK-101
title: Pin independent lab repositories and shared files
status: In Progress
assignee:
  - '@codex'
created_date: '2026-12-21T13:04:12Z'
updated_date: '2026-12-22T16:58:45Z'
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

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Scaffold independent lab repositories for Weeks 1–6 and 8–10 with three linked dummy exercise directories each. Preserve Lab 07.
2. Verify directory links, repository pins and optional checkout behavior.
3. Track tested builds, shared paths, release history and drift checks separately from the placeholder revisions.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Created private lab-01 through lab-06 and lab-08 through lab-10 with three placeholders each. Checked all 30 local exercise links, all nine new pins against pushed main branches, and default submodule skipping. The existing lab-07 pin 82daadd is six commits ahead of GitHub main 52a5084. Left that repository untouched. Placeholder revisions do not establish tested software or shared paths.
<!-- SECTION:NOTES:END -->
