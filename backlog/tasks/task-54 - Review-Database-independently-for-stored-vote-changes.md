---
id: TASK-54
title: Review Database independently for stored vote changes
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:18:58Z'
updated_date: '2026-12-20T23:32:00Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-53
references:
  - design/topics/database.md
  - design/model.md
modified_files:
  - design/topics/database.md
  - design/exercises/ex/EX-006.md
  - design/weeks/WEEK-07/plan.toml
  - design/weeks/WEEK-07/README.md
  - design/curriculum/scope.md
  - design/curriculum/competencies.html
ordinal: 54000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-53. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/database.md, the model and linked sources before comparing with the author’s conclusions. Which rows explain both counts when Ana switches to B and Ben stays on A? Check the Week 7 walkthrough.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The review records the revision or files examined and independently answers the case and its changed condition, citing evidence and limits.
- [x] #2 Trace members through the exercise, capability evidence and generated coverage. Check shared activities, minutes, guidance and assessment claims against the plans and grading rules.
- [x] #3 Record independent design/AGENTS.md check results and a verdict. Cite locations for findings and verify corrections or link outstanding follow-up tasks.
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
Reconstruct the two vote states from the sources, trace the scheduled evidence and assessment limits, compare with TASK-53, fix discrepancies and validate.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Independent reconstruction at a8af1e1 before reading TASK-53. CDR-002 and design/topics/database.md give poll 17 Ana A and Ben A (2,0), then committed Ana B and Ben A (1,1). For history, select the latest accepted version per poll and voter before grouping or require a current view if order is unknown. Distinct voters by historical choice would count Ana twice. Per design/model.md, the stored B weakens a lost-write explanation but cannot locate a display fault or establish independent selection with supplied filters.

EX-006 uses OP-005 and OP-001. SW-001 lacks CAP-001 and CAP-015 and SW-002 leaves access unverified. The original poll 17 lookup could miss a changed poll 18. Clarified EX-006 constraints and added a separate control lookup in database.md under Worked example. With separate SQLite writer and read-only connections the two snapshots matched and only the control query caught a deliberately changed poll 18.

design/curriculum/topic-coverage.md under Database matches WEEK-07/plan.toml. Guided inspect and repeat support W7-01/04 with sampled repeat-demo. Guided join and compare support W7-01/03 with optional debug-demo. Weeks 3 and 4 remain unknown. The first checkpoint samples IDs and logs without requiring SQL. The fourth X attempt leaves X at two distinct students and Y at one. Aligned plan.toml line 8 with curriculum/weeks.md under Verify the second repair, which checks Y on the dashboard without a separate SQL task. Ten unique activities including shared predict and deploy counted once total 45 + 55 minutes plus 80 routine. Per assessment/assessment.md Week 7 counting checks and practical checks, guided participation counts, while only API results (40/40/10) and report completeness (10) earn points.

Pass after corrections. Reviewed generated changes, all three design renderers and drift checks passed, tests passed (8 competencies, 6 tools, 15 weeks), git diff --check passed for design. No live pilot or measured timing.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pass after making the second poll independently observable and aligning the Week 7 summary with the dashboard check. SQLite fixture, timing arithmetic, all drift checks and 29 tests passed. Lecture Polls runtime access and student timings remain unverified.
<!-- SECTION:FINAL_SUMMARY:END -->
