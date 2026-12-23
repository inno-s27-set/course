---
id: TASK-153
title: Define expected operations inside course activities
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T07:21:36Z'
updated_date: '2026-12-23T07:51:32Z'
labels: []
dependencies: []
ordinal: 110000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shared operation IDs obscure what students must already know and what support changes in each activity.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel activities describe an ordered expected path with local actions, tools and learning roles
- [x] #2 Reviews and documentation distinguish prerequisites, planned learning and evidence
- [x] #3 Regenerated outputs and regression tests agree with the model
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
Migrate detailed activity sources and validation to ordered local operations. Trace required, introduced and practised learning in order, update guides and regenerate reviews. Verify contracts, renderers and tests.

Review operation ordering, tool classifications and generated evidence against the sources. Correct discrepancies, add regression coverage and rerun design checks.

Review labs 3, 4 and 7 against their capabilities and student instructions. Correct operation order, evidence, tools and practice roles. Regenerate affected outputs and verify design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Replaced global OP references with activity-owned ordered actions for 25 detailed activities. Kept OP pages as historical examples so existing links resolve. Reports separate expected results, prior learning, planned practice and sampled checks. Omitted tools remain unknown while empty lists represent reviewed tool-free work.

Verified 11 plans through load_plans, 47 actions, 109 passing tests, all renderer drift checks, ten lab README checks plus fixture, lecture build, identical projected slide text and scoped git diff checks. The separate plans.py pin guard rejects the eight edited, uncommitted labs Nickel sources. No commits or pin changes made.

Review found a missing post-commit refresh in the Week 7 expected path and a tool summary that included student practice and failed on omitted tool selections. Restored the refresh with explicit counts and restricted the summary to introductions. Exercise pages and plans show unknown versus tool-free actions. Topic evidence now identifies operation positions and counts only activities with explicit learning links, excluding 15 unlinked Week 3 minutes without changing the schedule. Verified 11 plans, 25 activities, 48 operations, 109 existing tests and two new regression tests, ten renderer checks, ten lab README checks plus fixture and scoped diff checks. The eight staged lab sources still differ from the course pin.

Lab review separated edits from running state in Weeks 3 and 4, restored baseline and control observations, and aligned Week 7 with the single replay, live API, preserved rows and supplied test input. The visible two-B case makes selection guided. Updated test expectations and added checks for recreation, the stale build, exercise order and API evidence. Verified 11 plans, 25 detailed activities, 64 operations, 111 design tests, ten renderer checks, ten lab README checks plus fixture, two Lab 7 backend tests, the candidate example and scoped diff checks. No live VM or database rehearsal. The existing labs pin guard still reports the eight modified Nickel files.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Labs 3, 4 and 7 distinguish configuration from running state, preserve comparison evidence and identify supplied help. Regenerated instructions and reviews agree with the corrected operations. All 111 design tests passed. The course pins labs commit ae39199 and plans.py validated all 11 weekly plans against it. Live staging and PostgreSQL remain unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
