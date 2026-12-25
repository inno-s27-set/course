---
id: TASK-203
title: Redistribute private assessment guidance to the assessment submodule
status: Done
assignee: []
created_date: '2026-12-25T20:05:43Z'
updated_date: '2026-12-25T20:15:31Z'
labels: []
dependencies: []
references:
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/assessment/grading.md
  - assessment/README.md
modified_files:
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/README.md
  - design/checks.md
  - assessment/README.md
  - assessment/exam.md
  - assessment/grading.md
  - assessment/operations.md
  - assessment/practical-checks.md
ordinal: 149000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
design/assessment mixes student-visible format (weights, deadlines, quiz and exam structure, report template, practical-check rules) with staff-only verdicts, marking calibration, variant authoring and operations. Students read generated course materials without the private checkout, while the assessment submodule is instructor-only (students never join the org). Move the staff-only guidance there and keep a student-facing summary in design/assessment so format, criteria and links stay discoverable.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Private submodule holds staff verdicts, borderline calibration, hint/independence credit rules, variant authoring and exam-blueprint guidance
- [x] #2 Private submodule holds staff operations moved from design/assessment (Moodle export, evidence retention, quiz marking/entry, spot-check expected responses and hints, defense-capacity rehearsal)
- [x] #3 design/assessment keeps student format: weights, passing and reassessment rules, deadlines/receipts/outages, quiz/lab/practical-check format, exam steps, report template, plain three minimums
- [x] #4 Week 7 published checker cases and points remain student-visible with the lab; only authoring notes are private
- [x] #5 Existing links and anchors resolve; generated outputs regenerated and design checks/tests pass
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
1. Inventory public links/anchors to design/assessment headings and renderer/test references
2. Create private assessment/grading.md, assessment/operations.md, assessment/practical-checks.md and extend assessment/exam.md with moved staff guidance verbatim
3. Replace moved detail in design/assessment/{assessment,exam,grading}.md with student-facing summaries, keeping headings/anchors and Week 7 published cases
4. Update assessment/README.md index, design/README.md if needed, then regenerate affected outputs
5. Run link search, renderers/checks and design tests; record backlog notes and finalize
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved staff grading calibration, operations and practical-check expected responses verbatim into assessment/{grading,operations,practical-checks}.md and defense-capacity rehearsal into assessment/exam.md. Public design/assessment files keep headings/anchors with student-facing summaries; Week 7 published cases/points retained. Verified: nix fmt (5 files, 0 changed), all renderer --check passes, tests OK (course_coverage 12, format_views 1, competency_records 5, registry 10, exercises 14, prerequisites 8, competencies 15, plans 38).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Redistributed design/assessment guidance: staff verdicts, borderline calibration, hint/independence rules, variant/exam blueprint, quiz/Moodle/roster operations, spot-check expected responses and defense rehearsal moved verbatim to the instructor-only assessment submodule (new grading.md, operations.md, practical-checks.md; extended exam.md). Public files keep every heading/anchor with student summaries of weights, passing/reassessment, deadlines, quiz/lab/practical-check format, exam steps/report template and plain minimums; Week 7 checker cases stay published. Verified with nix fmt, all renderer drift checks and eight design test suites (103 tests). No follow-ups; submodule pin updated in the course commit.
<!-- SECTION:FINAL_SUMMARY:END -->
