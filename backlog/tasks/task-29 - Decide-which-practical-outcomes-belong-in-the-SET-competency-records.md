---
id: TASK-29
title: Decide which practical outcomes belong in the SET competency records
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T16:51:20Z'
updated_date: '2026-12-20T17:06:03Z'
labels: []
dependencies:
  - TASK-28
references:
  - design/competencies/README.md
  - design/course-decisions/cdr/CDR-003.md
  - design/assessment/exam.md
documentation:
  - doc-1
modified_files:
  - design/curriculum/topic-outcomes.md
  - design/competencies/README.md
  - design/competencies/cmp/CMP-001.md
  - design/competencies/cmp/CMP-002.md
  - design/competencies/cmp/CMP-003.md
  - design/competencies/cmp/CMP-004.md
  - design/competencies/cmp/CMP-005.md
  - design/competencies/cmp/CMP-006.md
  - design/competencies/cmp/CMP-007.md
  - design/competencies/cmp/CMP-008.md
  - design/competencies/cmp/CMP-009.md
  - design/competencies/cmp/CMP-010.md
  - design/competencies/cmp/CMP-011.md
  - design/competencies/cmp/CMP-012.md
  - design/competencies/cmp/CMP-013.md
  - design/competencies/cmp/CMP-014.md
type: docs
ordinal: 29000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The six CMP records focus on investigation and evaluation. Some practical responsibilities may warrant their own targets, while others can be demonstrated within existing competencies. TASK-16 and TASK-15 cover the teaching sequence and generated catalogue separately.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Explain whether running a known revision, understanding code, verifying deployment, managing a small change and communicating evidence each warrant a separate CMP, belong within another CMP or remain supporting practice or deferred.
- [x] #2 Recommend whether to adopt, revise or defer CMP-005 and CMP-006, with reasons and any pending instructor decisions recorded.
- [x] #3 The index and affected records preserve IDs, distinguish proposals from adopted decisions and identify the independent performance, support and evidence for each retained target.
- [x] #4 Each target distinguishes practice, individual evidence and any proposed passing minimum, flagging gaps given one TA per 25 students and the limited defense time.
- [x] #5 Every independent action in the topic review has an explicit competency and a visible link to its record.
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
1. Compare the topic review with CDR-003 and the exam evidence map. Recommend where each practical action belongs and whether to retain the two proposals.
2. Document practice, individual evidence, proposed minimums and gaps in the six records and the shared defense limits in the index. Preserve statuses and grading rules.
3. Check record consistency, links, Markdown, renderer drift and competency tests.

4. Following instructor feedback, give every independent action in the topic review an explicit target, regardless of exam coverage. Map the actions to records and recheck coverage and evidence limits.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Mapped the five practical outcomes to supporting practice or existing decisions. A correct compliance verdict can coexist with a weak check, so recommend adopting both proposed records separately. The six-minute defense samples independence and leaves several skills unobserved. Instructor decisions on adoption and passing requirements remain in the index. Verified six IDs, titles, statuses and evidence sections, 48 links including anchors, ESLint, Prettier, design diff whitespace, both renderer drift checks and six competency tests. No live pilot conducted. No generated inputs changed.

Supersedes the six-record recommendation. Independent performance guides target selection even when the exam samples only part of it. Added CMP-007 through CMP-014 as proposals, linked all 14 actions and kept guided debugger participation separate. Verified one record per action, index titles and statuses, 124 links and anchors, ESLint on all changed design files, Prettier on competency files, design diff whitespace, both drift checks and six competency tests.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All 14 independent actions now have explicit competency records. Eight new proposals document practice, possible individual demonstrations and exam gaps without adding passing requirements. Coverage, links, lint, renderer drift and competency tests passed. Adoption and live pilot evidence remain pending.
<!-- SECTION:FINAL_SUMMARY:END -->
