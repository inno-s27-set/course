---
id: TASK-128
title: Assess causal explanations and live reasoning with known patches
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T14:46:23Z'
updated_date: '2026-12-22T15:08:48Z'
labels:
  - assessment
dependencies: []
references:
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/risks/risk/RISK-013.md
documentation:
  - doc-4
modified_files:
  - design/assessment/assessment.md
  - design/assessment/exam.md
  - design/assessment/grading.md
  - design/checks.md
  - design/risks/risk/RISK-013.md
  - design/curriculum/competencies.toml
  - design/curriculum/competencies.html
  - design/curriculum/scope.md
  - design/plans/plan/PLAN-011/plan.toml
  - design/plans/plan/PLAN-011/README.md
  - design/plans/review.md
ordinal: 89000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A student may know the cause before observing a failure. Report and defense criteria must let students describe that honestly while distinguishing rehearsal from reasoning.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Exam, assessment and report prompts accept prior knowledge and require competing predictions from the symptom, matched evidence, a comparison and a possible falsifier.
- [x] #2 The rubric distinguishes replay and supplied choices from independently predicting both repairs and choosing and interpreting a check on a changed condition.
- [x] #3 TA examples cover a memorized reversal and a justified repair, with consistent verdicts under existing supervision rules.
- [x] #4 RISK-013 and pilot checks address rehearsed answers earning unsupported credit and link to the existing investigation and calibration pilots.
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
1. Align exam and Week 7 prompts with doc-4, including prior knowledge, predictions, comparison and falsification.
2. Calibrate TA judgments for a reversal, a justified repair and supplied choices under existing supervision.
3. Link risk and pilot checks to TASK-95 and TASK-98 and review evidence mappings and validation.

4. Correct the remaining laptop restrictions and missing falsifier in the competency review and Week 11 plan, then regenerate all affected reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Aligned the Week 7 report, exam and TA criteria with doc-4. With all diffs available, the same inverse repair can earn different verdicts depending on causal evidence, measured comparison and decisions observed live. Preserve supervision and frozen submissions. RISK-013 and the TASK-95/TASK-98 pilot checks now trial unsupported credit instead of withholding patches. Reviewed competency mappings, template and test expectations. They already separate predictions and independent check choice from supplied help. git diff --check passed for the edited files. Pilot outcomes remain unverified.

Review correction: the earlier mapping review missed a laptop restriction and omitted the falsifier. Updated the investigation criterion and profiles, live criterion, evidence mapping and Week 11 plan to allow diff consultation, require reasoning before running the changed case and distinguish independent check choice and interpretation. Ran all five renderers with Python 3.14.10, reviewed affected outputs and passed git diff --check. Week 10 plan wording remains with the TASK-129 audit.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Aligned assessment, Week 11 and competency criteria with visible patches. TA examples and pilot checks distinguish justified repair decisions from replay. Independent review, five drift checks and 68 tests passed. Timing and grading agreement await pilots.
<!-- SECTION:FINAL_SUMMARY:END -->
