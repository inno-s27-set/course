---
id: TASK-110
title: Complete the Week 7 changed-vote teaching pilot
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:35:54Z'
updated_date: '2026-12-22T07:50:31Z'
labels:
  - curriculum
dependencies:
  - TASK-109
references:
  - design/plans/plan/PLAN-007/plan.toml
documentation:
  - doc-3
modified_files:
  - design/curriculum/competencies.html
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/exercises/README.md
  - design/helpers/test_competencies.py
  - design/helpers/test_plans.py
  - design/helpers/test_tools.py
  - design/plans/plan/PLAN-007/README.md
  - design/plans/plan/PLAN-007/plan.toml
  - design/problems/prob/PROB-003.md
  - design/software-variants/sv/SV-007.md
  - design/exercises/ex/EX-012.md
ordinal: 71000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Week 7 has ten lab activities but lacks scheduled exercise links, lecture details and several tool choices. Use it to test the proposed planning detail. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 PLAN-007 links the reviewed problem and exercises, accounts for standalone work and resolves OP-007 through OP-010 selections.
- [x] #2 The 90-minute lecture and 180-minute lab reconcile with the existing 45 and 55 minute investigations and routine time.
- [x] #3 Every outcome traces to practice and bounded evidence, including an explicit review of student choices, hints and the limits of API results.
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
1. Compare the opening and faulty states with PROB-003 and the exercise catalogue. Link the matching work and document the two-stage repair.
2. Schedule lecture and lab decisions, tools, support and evidence while preserving both investigation budgets.
3. Regenerate guides and verify assessment mappings, workload, links and design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
PROB-003 describes the intermediate 2/0 symptom. The opening uses a working build and a different lecture fixture protects the individual attempt. Split the old eight-minute join slot into five minutes for EX-006 and three for the EX-007 response comparison. EX-012 covers the two repairs because the page comparison alone cannot identify either fault. Prediction and claim review use saved evidence. VS Code, pytest, ./lab and Git cover OP-007 through OP-010 respectively. Applying patches is assumed.

Verified all five outcomes against lab decisions, results and bounded checks. The 90-minute lecture and 45 + 55 + 80 minute lab preserve checkpoint times at minutes 80 and 127. All three renderers and drift checks, 50 tests across four design suites, 163 local link checks and git diff --check for design passed. No build rehearsal was attempted. TASK-112 and TASK-116 cover software details and rehearsal.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Completed the Week 7 teaching plan and generated reviews. The schedule separates unaided observations from guided repairs and traces 3/0 to 2/0 to 1/1 with the control unchanged. All 50 design tests and drift checks passed. The timings and software remain unverified on a live build.
<!-- SECTION:FINAL_SUMMARY:END -->
