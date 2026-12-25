---
id: TASK-191.16
title: Generate weekly student revision tables
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:02:33Z'
updated_date: '2026-12-25T10:06:49Z'
labels:
  - curriculum
dependencies:
  - TASK-191.3
references:
  - design/assessment/assessment.md
documentation:
  - doc-9
modified_files:
  - design/README.md
  - design/helpers/render_revision.py
  - design/revision.md
parent_task_id: TASK-191
ordinal: 135000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need a way to revise previously covered material without extra homework.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Weekly tables link seen material and expected actions from the shared mappings
- [x] #2 Quiz scope follows the assessment guide, including cumulative revision, without exposing private content or promising questions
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
1. Select mapped lecture, lab and assigned reading teaching events and link catalogue items.
2. Generate eleven weekly revision tables with quiz scope and link them from the design index.
3. Verify actions, exclusions, links, quiz boundaries and regeneration.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Grouped catalogue links by teaching action using public event scopes and scheduled operations. Excluded assumptions, mentions, unresolved items, private sources and assessment events. Weeks 10 and 11 revisit prerequisite weeks using public plan goals because assessment records do not establish new teaching. Planned coverage cannot establish attendance or mastery.

Passed render_revision.py --check, 10 course coverage unit tests, index diff check and direct checks of 241 links and anchors, eleven tables, nine quiz ranges and injected private, check and quiz events. Unrelated full design suite skipped. Persistent drift testing belongs to TASK-191.17.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated and indexed eleven weekly revision tables. Quiz 1 covers week 1 alone and quizzes 2–9 include all eligible earlier weeks within the preparation budget. Regeneration, links, scope, privacy and coverage tests passed. Students should use rows matching what their group covered.
<!-- SECTION:FINAL_SUMMARY:END -->
