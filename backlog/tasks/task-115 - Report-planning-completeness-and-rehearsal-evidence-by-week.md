---
id: TASK-115
title: Report planning completeness and rehearsal evidence by week
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:36:20Z'
updated_date: '2026-12-22T08:28:05Z'
labels:
  - curriculum
dependencies:
  - TASK-114
  - TASK-107
references:
  - design/helpers/render_scope.py
documentation:
  - doc-3
modified_files:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/render_scope.py
  - design/helpers/render_readiness.py
  - design/helpers/test_readiness.py
  - design/plans/README.md
  - design/plans/review.md
ordinal: 76000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Draft status alone cannot tell staff whether a plan can support tool analysis, software preparation or delivery. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All weeks show outline, learning design, activity design, implementation specification and rehearsal with source-linked gaps.
- [x] #2 Automated completeness and human review are distinguishable. A build alone cannot establish rehearsal.
- [x] #3 Tests cover partial plans, missing evidence, stale revisions and a timed successful rehearsal. Both pilots are reviewed before rollout.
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
1. Generate a separate weekly review linked from the plan register and reuse the shared validators and brief requirements. 2. Distinguish structural gaps, instructor judgment and optional timed evidence against matching source inputs and a pinned build. 3. Test partial, stale and successful evidence, compare Weeks 3 and 7, and document authoring and validation.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Generated a source-linked weekly review independent of editorial status. Four structural checks stay separate from explicit instructor judgments and a timed, pinned walkthrough. The revision covers weekly plan, variant, target, check profiles, constraints, outcome competencies and scheduled exercises and capabilities. All scenario results are required separately, even for repeated observations. The authoring guide compares the two pilots. Week 3 remains unavailable despite complete planning fields. Week 7 still lacks staff tool supply information. Neither pilot has instructor acceptance or rehearsal evidence. Five renderers and drift checks and all 68 tests passed. Design diff check passed. Repository-wide diff check still flags pre-existing syllabus.md:208. Only synthetic evidence was tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added weekly planning and rehearsal reporting for all 11 weeks. Independent review confirmed separate scenario evidence, stale input checks and both pilot assessments. All 68 tests and five drift checks passed. Rehearsal tests use synthetic evidence only. No instructor verdict or live rehearsal was recorded.
<!-- SECTION:FINAL_SUMMARY:END -->
