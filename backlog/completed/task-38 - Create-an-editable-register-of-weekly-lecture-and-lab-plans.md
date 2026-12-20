---
id: TASK-38
title: Create an editable register of weekly lecture and lab plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T18:21:07Z'
updated_date: '2026-12-20T18:25:47Z'
labels: []
dependencies: []
references:
  - design/weeks/README.md
  - design/weeks/schedule.toml
  - design/weeks/WEEK-07/plan.toml
  - design/helpers/README.md
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/curriculum/competencies.toml
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/scope.toml
  - design/curriculum/tools.md
  - design/curriculum/weeks.md
  - design/handoff.md
  - design/helpers/README.md
  - design/helpers/render_competencies.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/review.template.html
  - design/helpers/test_competencies.py
  - design/helpers/test_tools.py
  - design/model.md
  - design/pilots/week7/week7-workload.md
  - design/pilots/week7/week7.md
  - design/pilots/week7/week7.toml
  - design/topics/database.md
  - design/helpers/test_weeks.py
  - design/helpers/week_plans.py
  - design/weeks/README.md
  - design/weeks/WEEK-01/README.md
  - design/weeks/WEEK-01/plan.toml
  - design/weeks/WEEK-02/README.md
  - design/weeks/WEEK-02/plan.toml
  - design/weeks/WEEK-03/README.md
  - design/weeks/WEEK-03/plan.toml
  - design/weeks/WEEK-04/README.md
  - design/weeks/WEEK-04/plan.toml
  - design/weeks/WEEK-05/README.md
  - design/weeks/WEEK-05/plan.toml
  - design/weeks/WEEK-06/README.md
  - design/weeks/WEEK-06/plan.toml
  - design/weeks/WEEK-07/README.md
  - design/weeks/WEEK-07/plan.toml
  - design/weeks/WEEK-08/README.md
  - design/weeks/WEEK-08/plan.toml
  - design/weeks/WEEK-09/README.md
  - design/weeks/WEEK-09/plan.toml
  - design/weeks/WEEK-10/README.md
  - design/weeks/WEEK-10/plan.toml
  - design/weeks/WEEK-11/README.md
  - design/weeks/WEEK-11/plan.toml
  - design/weeks/schedule.toml
ordinal: 38000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The proposed schedule lives in curriculum/scope.toml while the detailed counting plan sits beside a workload study in pilots/week7. Instructors need to revise one week at a time and change teaching order without renaming records or maintaining multiple schedules. Preserve the existing Debugging Gym material as an alternative. TASK-16 covers adaptation to Lecture Polls.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each plan has a stable design/weeks/WEEK-NN/ directory with editable plan.toml and a generated README.md. A draft with only a title and proposed problem renders successfully.
- [x] #2 Plans support separate lecture and lab activities and time budgets, status, prerequisites, outcomes, operations, tools, competencies and assessment evidence.
- [x] #3 design/weeks/schedule.toml defines teaching order. The generated register and plan READMEs show scheduled positions separately from stable IDs and retain working links after reordering.
- [x] #4 Migrate the eleven scope entries and detailed Week 7 plan without losing problem keys, timings or evidence mappings. Keep the workload study and simulation under pilots/week7/.
- [x] #5 Scope, tool exposure and competency views read the register without a duplicate schedule. Update design navigation, editing instructions and affected links.
- [x] #6 Renderer drift checks and tests pass, including partial drafts, valid reordering, duplicate or unknown schedule IDs and prerequisite order violations.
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
1. Split existing schedule data into stable WEEK-NN records and migrate the detailed counting guide.
2. Read the schedule and plans once per renderer, derive positions, and generate register and plan pages.
3. Update links and guidance, test drafts and reordering, and compare the migration against the original data.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated the eleven problem keys to WEEK-NN plans. The schedule owns ordering and the existing W7 evidence IDs stay unchanged. The workload simulation remains under pilots. The existing competency and tool tests pass, and the regenerated competency HTML is unchanged for the original order.

Compared every migrated scope and counting field against HEAD. All 18 tests and three renderer drift checks passed. Verified links and anchors in 23 Markdown files, ran the workload simulation and git diff --check, and exercised the reordered Week 8 filter with a Node DOM stub. The earlier narrative preserves its historical numbering. Only counting has reviewed tool evidence.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added eleven editable week records, generated their register and guides, and connected the curriculum reviews to one teaching order. Drafts can start with a title and problem. Verified data preservation, reordering, invalid schedules, links, timing and evidence. Lecture Polls adaptation remains in TASK-16.
<!-- SECTION:FINAL_SUMMARY:END -->
