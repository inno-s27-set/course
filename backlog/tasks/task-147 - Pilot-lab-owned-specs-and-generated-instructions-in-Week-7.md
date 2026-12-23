---
id: TASK-147
title: Pilot lab-owned specs and generated instructions in Week 7
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:50:35Z'
updated_date: '2026-12-23T09:05:20Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-144
  - TASK-146
references:
  - labs/lab-07
  - design/curriculum/week-7.md
documentation:
  - doc-6
modified_files:
  - design/curriculum/week-7.md
  - design/plans/plan/PLAN-007/plan.ncl
  - design/plans/plan/PLAN-007/README.md
  - design/plans/review.md
  - design/topics/backend.md
ordinal: 104000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Week 7 has working software, a setup exercise, three practical exercises and slide-level lecture coverage. It can expose losses in evidence or scheduling before other labs migrate.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The pinned LAB-07 maps EX-015 (setup), EX-006, EX-013 and EX-014 to EX-01, EX-02, EX-03 and EX-04 respectively. Generated READMEs preserve the runnable tasks, links, fixtures and reset instructions.
- [x] #2 PLAN-007 references Lecture 7 and LAB-07. Regenerated reports preserve the 90 and 180 minute budgets, investigations, activity evidence, check links and rehearsal gaps for TASK-116.
- [x] #3 Review the vote handler prerequisite against Week 6 sources. Record supported links and gaps, and verify the instructor build, student output and course-only checks.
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
1. Compare the pinned Week 7 schedule and student sources with the historical IDs and reconcile the setup numbering.
2. Trace handler lookup to Week 6 and distinguish proposed evidence from mapped teaching and checks.
3. Verify report parity, student staging and isolated course-only checks, then record evidence.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Verified the original mappings EX-006 → EX-01, EX-013 → EX-02 and EX-014 → EX-03 against the course parent of d0e8a03 and its labs pin 1746696. All three historical READMEs passed the drift check. Course d0e8a03 then scheduled setup as EX-01 (formerly EX-015). Current pin 0694756 uses EX-02, EX-03 and EX-04 for the original tasks. Kept the setup allocation and current references intact pending reconciliation of criterion 1.

Week 6 draft EX-02 asks for handler lookup. Its check samples branch inspection. CMP-015 covers route matching, so no new concept or unsupported teaching credit was added. Corrected the pilot and backend guide and regenerated PLAN-007 and its review fingerprint. The 90-minute lecture, 45 + 55 + 80 lab minutes, evidence, checkpoints and TASK-116 rehearsal gaps are unchanged.

All 110 design tests and six weekly drift checks passed. In a course-only archive, session and fixture validation, fixture README checks and 16 tests passed with the private checkout test skipped. Staged all four student pages without Nickel, checked links and reset instructions, ran six backend tests with disposable PostgreSQL and reproduced both the 3/0 → 2/0 → 1/1 replay and the even split counterexample. Browser rehearsal and timing remain for TASK-116.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Kept setup as EX-01 and the three practical exercises as EX-02 through EX-04 with user approval. Verified the four generated guides, instructor reports, course-only checks and both student replays. All 110 design tests and six backend tests passed. Corrected the Week 7 guide to flag unverified prior handler practice. TASK-116 retains browser rehearsal, timing and observation of route hints.
<!-- SECTION:FINAL_SUMMARY:END -->

## Questions & answers

<!-- SECTION:QUESTIONS:BEGIN -->
### Q1

Asked 2026-12-23T09:03:16Z by @codex

> Should criterion 1 retain the original mapping as history and use EX-02 through EX-04 at the current pin, where d0e8a03 reserved EX-01 for setup?

Answered 2026-12-23T09:05:02Z by @codex

> The user approved the current mapping. Keep setup as EX-01 and the original three tasks as EX-02 through EX-04.
<!-- SECTION:QUESTIONS:END -->
