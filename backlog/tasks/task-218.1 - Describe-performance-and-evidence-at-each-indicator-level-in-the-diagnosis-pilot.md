---
id: TASK-218.1
title: >-
  Describe performance and evidence at each indicator level in the diagnosis
  pilot
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T11:07:32Z'
updated_date: '2026-12-26T11:12:22Z'
labels:
  - curriculum
dependencies: []
references:
  - design/competencies/competency.ncl
  - design/competencies/cmp/diagnose_discrepancy.ncl
documentation:
  - doc-10
modified_files:
  - >-
    backlog/docs/doc-10 -
    Competency-indicators-proficiency-levels-and-SET-course-expectations.md
  - >-
    backlog/tasks/task-219 -
    Publish-entry-minimum-and-target-proficiency-for-SET-indicators.md
  - design/competencies/cmp/diagnose_discrepancy.md
  - design/competencies/cmp/diagnose_discrepancy.ncl
  - design/competencies/competency.ncl
  - design/curriculum/competencies.html
  - design/helpers/README.md
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_competency_records.py
  - design/helpers/tests/test_competency_records.py
  - design/plans/review.md
parent_task_id: TASK-218
ordinal: 143000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A student may interpret a supplied lookup correctly while still needing help choosing one. A single support note obscures which decisions each level leaves to the student. The diagnosis pilot also repeats the indicator actions in a separate evidence list. Resolve these issues before expanding the pilot.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The diagnosis record uses description in place of expected_performance and drops the duplicate observable_evidence list. Proficiency is judged separately for each of the four indicators.
- [x] #2 Each indicator has levels.basic, levels.intermediate and levels.advanced. Each level has performance stating the conditions, supplied help and student action, and evidence stating what an instructor can inspect. No separate indicator support or shared evidence field remains.
- [x] #3 The generated diagnosis page distinguishes interpreting a supplied lookup from independently choosing one on a changed case. Existing evidence limits, pilot status and exam rules are preserved.
- [x] #4 DOC-10, authoring guidance and TASK-219 agree that entry, minimum and target belong inside each indicator in its competency record. TASK-219 owns publishing expectations. No thresholds are set here.
- [x] #5 Tests cover missing or blank level fields, generated output and compatibility with unmigrated competencies through TASK-220.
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
1. Validate the two record formats and migrate the four diagnosis indicators to performance and evidence per level.
2. Update both renderers, authoring guidance, DOC-10 and TASK-219 while retaining the exam proposal.
3. Test malformed records and compatibility, regenerate design outputs and verify drift and the full suite.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The contract accepts either a complete legacy overview or a description and nonempty indicators. Rejecting mixed formats avoids duplicate sources during TASK-220. Each level pairs the conditions and student action with inspectable evidence. General interpretation limits remain in evidence_notes. DOC-10 and TASK-219 now place expectations inside indicators. Verified the generated exam section and all subsequent sections are unchanged. The HTML review uses the new description. Week 3 and 7 input revisions refreshed.

All design renderers and drift checks, wiki, plan validation, lab README checks and git diff --check passed. Full pytest passed 208 tests. Focused competency tests passed 11 tests and 31 subtests. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated all four diagnosis indicators to performance and evidence per level, including supplied guidance in performance. The exam proposal is unchanged. Updated DOC-10 and TASK-219. All checks passed. TASK-219 owns expectations and TASK-220 owns the remaining records.
<!-- SECTION:FINAL_SUMMARY:END -->
