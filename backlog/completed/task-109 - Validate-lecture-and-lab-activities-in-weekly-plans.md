---
id: TASK-109
title: Validate lecture and lab activities in weekly plans
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:35:53Z'
updated_date: '2026-12-22T07:44:54Z'
labels:
  - curriculum
dependencies:
  - TASK-108
references:
  - design/helpers/plans.py
documentation:
  - doc-3
modified_files:
  - design/curriculum/competencies.html
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render_competencies.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/review.template.html
  - design/helpers/test_competencies.py
  - design/helpers/test_plans.py
  - design/plans/plan/PLAN-003/README.md
  - design/plans/plan/PLAN-004/README.md
  - design/plans/plan/PLAN-007/README.md
ordinal: 70000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lecture summaries and lab prose cannot reliably identify who operates a tool, what help students receive or which observation they produce. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A detailed plan can record timed demonstrations, student work, support, decisions, results, item roles and tool choices while summary plans still load.
- [x] #2 Validation checks references, teaching order, role consistency and separate time budgets without double-counting shared work.
- [x] #3 Generated instructor guides and tests cover standalone activities, split exercises, no-operation reasoning and omitted versus empty records.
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
1. Extend the shared plan reader and move existing pilot schedule checks there. Preserve summary inputs and lab IDs.
2. Render lecture and lab activities in teaching order, resolve tool choices and keep demonstrations separate from practice.
3. Document fields, test valid and invalid schedules and workload timing, regenerate and check all design views.

4. Show the full lab duration alongside investigation time in instructor guides and use the scheduled session budget in the competency review navigation.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept top-level activities as the lab clock so existing IDs, checkpoints and workload calculations stay stable. Optional lecture.activities precede them for reference checks and teaching coverage. Staff demonstrations cannot claim student decisions or practice. Empty arrays record reviewed absence and omitted fields remain unknown. Local tool selections override only the named operations.

All 49 tests and three renderer drift checks passed with /usr/bin/python3. Reviewed generated diffs and verified 604 local Markdown links including anchors. The fixture adds 90 mapped minutes to 87 without changing the 100-minute investigation budget or TA schedule. Scoped whitespace check passed. Full git diff --check reports pre-existing trailing whitespace in syllabus.md line 208, left untouched. No design checks skipped.

After clarification, the competency schedule reads full lab or defense minutes directly from each plan. The three detailed instructor guides show 180 minutes including 100 for investigations and 80 for the routine. Verified all eleven schedule buttons and reran 49 tests and three drift checks successfully.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Validated lecture and lab activities, tools, roles, prerequisites and independent budgets. Generated instructor guides show the 180-minute lab breakdown. The competency schedule uses full session budgets. All 49 tests and three drift checks pass. Week 7 lecture content and cross-week tool reporting remain for TASK-110 and TASK-111.
<!-- SECTION:FINAL_SUMMARY:END -->
