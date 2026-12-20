---
id: TASK-45
title: Separate course capability and software catalogues from exercises
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T22:57:32Z'
updated_date: '2026-12-20T22:58:15Z'
labels: []
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/exercises/README.md
  - design/exercises/capabilities.md
  - design/exercises/ex/EX-001.md
  - design/exercises/sw/SW-001.md
  - design/exercises/sw/SW-002.md
  - design/model.md
  - design/capabilities/README.md
  - design/capabilities/cap/CAP-001.md
  - design/capabilities/cap/CAP-002.md
  - design/capabilities/cap/CAP-003.md
  - design/capabilities/cap/CAP-004.md
  - design/capabilities/cap/CAP-005.md
  - design/software/README.md
  - design/software/sw/SW-001.md
  - design/software/sw/SW-002.md
ordinal: 45000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Capabilities and software can serve multiple exercises and need independent homes in the design index.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each record type has its own directory and guide with stable IDs.
- [x] #2 Links resolve and course design checks pass.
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
Keep exercises/ex, move software to software/sw and split capability headings into capabilities/cap records. Update guides and links, then run design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the existing exercise path for generated week links. Individual capability files follow the course catalogue convention and give each test a stable link.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Separated the three catalogues and updated guides and references. Local catalogue links and anchors, all three renderer checks and 27 tests passed. No generated changes required.
<!-- SECTION:FINAL_SUMMARY:END -->
