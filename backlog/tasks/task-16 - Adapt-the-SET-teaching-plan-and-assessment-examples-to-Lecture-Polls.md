---
id: TASK-16
title: Adapt the SET teaching plan and assessment examples to Lecture Polls
status: To Do
assignee: []
created_date: '2026-12-20T08:16:27Z'
updated_date: '2026-12-20T16:16:53Z'
labels: []
dependencies:
  - TASK-22
references:
  - design/course-decisions/cdr/CDR-002.md
  - design/curriculum/weeks.md
  - design/assessment/exam.md
  - >-
    https://github.com/inno-s27-set/lecture-polls/blob/main/docs/quality-requirements/QR-001.md
  - >-
    https://github.com/inno-s27-set/lecture-polls/blob/main/backlog/tasks/task-1%20-%20Document-ISO-25010-quality-requirements-and-checks-for-Lecture-Polls.md
documentation:
  - doc-1
type: docs
ordinal: 16000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
CDR-002 selects Lecture Polls for the pilot, but instructors following the detailed schedule still encounter Debugging Gym workflows and workload estimates. They need a coherent teaching sequence for the voting rules and the individual investigation exam.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The teaching plan and generated scope progress from Python voting rules to tracing a changed vote through HTTP and SQL, then to an unfamiliar incident and live defense.
- [ ] #2 Practice and assessment examples identify observable evidence for the latest-choice rule, including a wrong tally that preserves the total vote count.
- [ ] #3 The plan identifies which timing and workload estimates need a new pilot and confines Debugging Gym to alternative or historical material.
- [ ] #4 The proposed sequence budgets adaptation, investigation, resets and verification within 800 minutes across labs 2–9 and identifies what to defer if novice timings exceed the budget.
- [ ] #5 For the TASK-25 pilot, introduce debugger practice before the first lab 5 visit. Each lab offers eligible checkpoints for investigation (2–4), debugger use (5–6) or evaluation (7–9), with published questions and staff follow-ups and hints.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
