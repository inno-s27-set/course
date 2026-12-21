---
id: TASK-70
title: Represent engineering problems independently of teaching plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T05:52:01Z'
updated_date: '2026-12-21T05:53:31Z'
labels: []
dependencies: []
ordinal: 31000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course designers need to reuse engineering situations across exercises and plans without tying their identity to a week.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Model and glossary distinguish problems, exercises and plans and identify link ownership.
- [x] #2 Indexed problem records link to exercises and existing plans reference relevant problems.
- [x] #3 Generated reviews and design checks pass.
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
Document the agreed problem relationships. Add persistence, staging and changed-vote records. Link the matching draft plans with an optional problem_id and test generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Problem records own exercise links. Optional problem_id keeps existing prompts and plan keys intact and permits incremental adoption. Verified all three renderers in check mode, all 30 tests, 370 local link targets and git diff --check for design.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added three engineering problems, documented relationships and generated links for the two matching plans. The changed-vote case is a proposed example without a scheduled plan. All design checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
