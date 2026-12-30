---
id: TASK-296
title: Align private quiz operations with exact competency levels
status: To Do
assignee: []
created_date: '2026-12-29T22:28:30Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-293
references:
  - assessment/quizzes
  - assessment/operations.md
  - design/checks.md
  - design/helpers/course_coverage.py
  - TASK-192
  - TASK-221
documentation:
  - doc-23
  - doc-14
ordinal: 173000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A quiz that supplies observations can test interpretation without testing the procedure that produced them. Broad competency references in private quiz solutions leave the intended performance unclear and can overstate what a student demonstrates.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every private quiz operation omits tools. Competency references in prerequisites and assessment targets resolve to exact levels supported by the prompt, allowed help and expected response. Retain valid concept and principle assessments.
- [ ] #2 Supplied traces, rows and command output confer no collection or execution credit. Each replaced broad reference has a justified mapping or an explicit review gap. No automatic Basic assignment or unsupported individual attainment claim is introduced.
- [ ] #3 Private quiz validation and representative public-safe tests cover tool-free interpretation, exact target aggregation and a check counted once across solution steps. Existing scoring, eligibility and timing are preserved.
- [ ] #4 Course reports and the pinned assessment revision agree. Public outputs reveal no private questions, keys or solutions. Record preparation and individual evidence gaps for TASK-192 and TASK-221 at the appropriate visibility.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
