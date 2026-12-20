---
id: TASK-15
title: Map the generated SET competency catalogue to CMP identifiers
status: To Do
assignee: []
created_date: '2026-12-20T08:10:55Z'
updated_date: '2026-12-20T16:00:14Z'
labels: []
dependencies:
  - TASK-14
  - TASK-16
  - TASK-24
documentation:
  - doc-1
ordinal: 15000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The TOML and HTML catalogue describe earlier lab problems. Instructors need to see which current competencies those activities practise and which have individual evidence.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 competencies.toml maps relevant problems and checks to valid CMP IDs while preserving problem keys and identifying gaps.
- [ ] #2 Regenerated competencies.html links to the authoritative targets and distinguishes practice from individual evidence for each CMP.
- [ ] #3 Renderer tests reject unknown IDs and both drift checks and the competency tests pass.
- [ ] #4 The review distinguishes historical evidence from planned Lecture Polls checks and identifies competencies supported only by automatic results.
- [ ] #5 The catalogue and tests place live debugger observation in the formative lab pilot, distinguish guided participation from independent evidence and remove the separate defense requirement.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
