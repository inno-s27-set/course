---
id: TASK-267
title: Derive assessed tools from checkpoint and quiz operations
status: To Do
assignee: []
created_date: '2026-12-27T22:37:40Z'
labels:
  - curriculum
  - assessment
dependencies:
  - TASK-265
references:
  - design/helpers/render/render_tools.py
  - design/helpers/render/render_readiness.py
  - assessment
documentation:
  - doc-17
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Check-wide tested-tools obscures which action demonstrates proficiency. Lab 03 EX-02 uses curl for the retry and Docker Compose for service comparison. Assessments and readiness reports need this distinction across public exercises and private quizzes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Exercise checks and private quiz operations classify tools at the relevant action. The pinned assessment revision and course exports agree, and private question content stays private.
- [ ] #2 Coverage attributes assessed tools to the correct operation. Check summaries deduplicate targets and preserve assessment eligibility, guidance and the distinction between unknown and explicitly empty declarations.
- [ ] #3 Tests cover the Lab 03 split, repeated targets, supporting use, missing declarations and paper questions. Regenerated readiness and tool reports account for any changes.
- [ ] #4 The check-level tested-tools contract, readers and authoring instructions are retired after migration. Validation detects stale declarations.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
