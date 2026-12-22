---
id: TASK-129
title: Align lab release guidance and the Week 7 investigation with visible faults
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T14:46:24Z'
updated_date: '2026-12-22T15:13:19Z'
labels:
  - curriculum
dependencies: []
references:
  - design/delivery/lab-lifecycle.md
  - design/software-variants/README.md
  - design/plans/plan/PLAN-007/plan.toml
documentation:
  - doc-4
modified_files:
  - >-
    backlog/tasks/task-125 -
    Detail-Week-11-frozen-submission-defense-and-its-software-brief.md
  - design/curriculum/competencies.html
  - design/curriculum/scope.md
  - design/curriculum/weeks.md
  - design/delivery/lab-lifecycle.md
  - design/plans/README.md
  - design/plans/plan/PLAN-007/README.md
  - design/plans/plan/PLAN-007/plan.toml
  - design/plans/plan/PLAN-008/README.md
  - design/plans/plan/PLAN-008/plan.toml
  - design/plans/plan/PLAN-010/README.md
  - design/plans/plan/PLAN-010/plan.toml
  - design/plans/review.md
  - design/software-variants/README.md
  - design/software-variants/briefs/SV-003.md
  - design/software-variants/briefs/SV-007.md
  - design/software-variants/briefs/SV-010.md
  - design/software-variants/briefs/SV-011.md
  - design/software-variants/sv/SV-003.md
  - design/software-variants/sv/SV-007.md
  - design/software-variants/sv/SV-010.md
  - design/software-variants/sv/SV-011.md
  - design/topics/database.md
ordinal: 90000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The working build, fault changes and repair candidates can all be inspected. Students need comparable starting states and exercises that still require evidence after reading the diffs.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Release and variant guidance distinguishes student-visible source and patches from private staff judgments and history, with reproducible reset that preserves student edits.
- [x] #2 Week 7 prompts and checks cover the working switch, both faults, intermediate and final counts, and the unchanged control without requiring a hidden diff or a fictional discovery sequence.
- [x] #3 The plan identifies where students compare repairs from equivalent states, justify a distinguishing case and verify the result within the time budget, flagging untested assumptions for TASK-116.
- [x] #4 Audit remaining weekly sources for secrecy-dependent claims, reconcile with TASK-124 and TASK-125, regenerate affected views and run design checks.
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
1. Audit the weekly plans, variants and release instructions against doc-4 and TASK-116, TASK-124 and TASK-125.
2. Revise release and reset guidance, Week 7 prompts, evidence and timed repair comparison. Keep later exam detail in its own tasks.
3. Regenerate all design views, review affected outputs and verify drift and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Audited all eleven weekly plans and variants. Updated Week 3 probe guidance, Week 8 passing-run wording and Week 10 and 11 scope for TASK-124 and TASK-125. The defense asks for reasoned predictions before execution with diffs available. TASK-125 AC #2 was aligned separately in the same change. The release guidance separates visible source and patches from private staff judgments and history and tests reset with edits present.

Week 7 checks the working switch, both faults, 3/0 → 2/0 → 1/1 and the stored control even when its faulty API reports 3/0. Comparing the tally patch alone with both repairs on fresh local seeds exposes 2/1 versus 1/1 without another staging deployment. The supplied case tests justification, leaving independent selection open. TASK-116 must verify the prepared copies, resets, 7-minute comparison and 8-minute deployment within the unmeasured 45 + 55 minute budget. Regenerated all five views and reviewed the affected outputs. git diff --check -- design passed.

Aligned the filter step, walkthrough and restrict scenario with the report. Request both polls after filtering and record 2/0 for 17 and 1/0 for 18. The control returned 3/0 before filtering. Its unchanged A is now the only selected vote, so the B miscredit cannot affect it. Regenerated the views and checked both generated instructions.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Aligned release and reset guidance, weekly sources and TASK-125 with visible patches. Week 7 compares candidate repairs from matching seeds and checks both polls at each stage. Independent review, five drift checks and 68 tests passed. TASK-116 still needs to time the comparison and deployment.
<!-- SECTION:FINAL_SUMMARY:END -->
