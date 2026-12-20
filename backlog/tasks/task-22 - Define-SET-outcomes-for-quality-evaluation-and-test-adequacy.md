---
id: TASK-22
title: Define SET outcomes for quality evaluation and test adequacy
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T09:41:12Z'
updated_date: '2026-12-20T16:06:03Z'
labels: []
dependencies:
  - TASK-21
references:
  - design/curriculum/competencies.md
  - design/course-decisions/cdr/CDR-003.md
  - design/assessment/exam.md
documentation:
  - doc-1
modified_files:
  - design/curriculum/competencies.md
  - design/course-decisions/cdr/CDR-003.md
ordinal: 22000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The four current targets focus on faults. Students also need to judge a compliant system and recognize when passing tests leave a requirement unchecked.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The objective covers evaluation, diagnosis and change selection. CMP-001 through CMP-004 retain their IDs and address supplied criteria, tradeoffs and rejecting all candidates.
- [x] #2 Proposed CMP-005 and CMP-006 distinguish evidence of compliance from adequacy of checks, with dependencies, independent decisions, permitted support and observable evidence for each.
- [x] #3 A worked example separates a passing check from an unverified claim. Supporting operations including debugger use have an explicit relationship to the targets.
- [x] #4 The pilot treats debugger use as a supporting skill practiced by everyone and observed individually in a formative lab check. Guided completion establishes participation only. There is no separate debugger proficiency minimum.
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
1. Revise the objective and CMP-004, retaining the original IDs and linking the proposal from CDR-003.
2. Draft CMP-005 and CMP-006 and distinguish supporting operations and guided participation from independent evidence.
3. Walk through a tally check, a compliant result and two unacceptable repairs. Verify links, renderer drift and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Preserved CMP-001–004 and separated compliance from test adequacy because a passing total hides the wrong distribution. Mandatory criteria rule out unacceptable patches before weighing preferences. Guided debugger participation cannot establish independent reasoning. Verified local links and anchors, replayed tally assertions with illustrative timings, checked both renderers, ran six design tests, ESLint and Prettier. Scoped whitespace check passed. Unrelated syllabus.md line 210 fails the global check.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Expanded the objective and CMP-004, proposed CMP-005 and CMP-006, and linked the pilot from CDR-003. The worked example verifies a compliant run and two different rejection reasons. All scoped checks passed. Timings are illustrative. Exam and grading alignment remains in TASK-24.
<!-- SECTION:FINAL_SUMMARY:END -->
