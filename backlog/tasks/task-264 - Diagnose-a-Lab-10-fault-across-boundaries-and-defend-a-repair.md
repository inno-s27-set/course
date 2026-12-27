---
id: TASK-264
title: Diagnose a Lab 10 fault across boundaries and defend a repair
status: To Do
assignee: []
created_date: '2026-12-27T21:32:07Z'
updated_date: '2026-12-27T21:36:48Z'
labels:
  - curriculum
  - labs
dependencies:
  - TASK-115
  - TASK-261
references:
  - labs/lab-10/lab/lab.ncl
  - design/plans/plan/PLAN-10/plan.ncl
documentation:
  - doc-16
  - doc-3
  - doc-4
ordinal: 159000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The supervised assessment needs an executable incident that remains discriminating when students can inspect every patch. Hand the fixture and assessment brief to TASK-95 for the pilot.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Separate resettable working copies expose the baseline, fault, both candidate repairs, a changed input and all three familiar signals.
- [ ] #2 Student materials state the incident and criteria without prescribing steps. The rubric rewards matched evidence across a boundary, elimination of a competing cause and a discriminating prediction.
- [ ] #3 Instructor replay verifies the candidate comparison under changed input and documents a valid evidence path without requiring irrelevant signals or new tools.
- [ ] #4 Provide the working implementation, fault changes and all repair candidates, and require matched observations across a boundary.
- [ ] #5 Restore the same starting state for each candidate patch and test a distinguishing input.
- [ ] #6 Verify the chosen repair on original and comparison cases under exam support rules.
- [ ] #7 The Week 10 plan, scheduled exercises, instructor brief and generated reviews reconcile time, decisions, tools, support, evidence and software needs with explicit unresolved gaps.
- [ ] #8 The rubric accepts justified signal selection and requires evidence beyond reading patches. No new infrastructure or prescribed investigation sequence is introduced.
- [ ] #9 The lab runs and resets from its own snapshot. Provide a baseline and change for regressions and all candidate patches up front for repair comparisons.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Incorporates the teaching brief and validation criteria from TASK-124.
<!-- SECTION:NOTES:END -->
