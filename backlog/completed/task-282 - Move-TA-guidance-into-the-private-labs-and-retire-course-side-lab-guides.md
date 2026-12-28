---
id: TASK-282
title: Move TA guidance into the private labs and retire course-side lab guides
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T21:15:48Z'
updated_date: '2026-12-28T21:52:57Z'
labels:
  - labs
  - nickel
dependencies:
  - TASK-281
references:
  - design/labs/instructor
documentation:
  - doc-20
modified_files:
  - design/AGENTS.md
  - design/assessment/lab-guidance.ncl
  - design/competencies/cmp/recover-service.md
  - design/competencies/cmp/recover-service.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/progression.md
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/curriculum/weeks.md
  - design/delivery/evaluate-evidence.md
  - design/delivery/lab-guidance.ncl
  - design/delivery/trace-vote.md
  - design/delivery/verify-release.md
  - design/handoff.md
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/TA.md
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_lab_readmes.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/review.template.html
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_views.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tools.py
  - design/labs/README.md
  - design/labs/instructor/lab-01.ncl
  - design/labs/instructor/lab-02.ncl
  - design/labs/instructor/lab-03.ncl
  - design/labs/instructor/lab-04.ncl
  - design/labs/instructor/lab-07.ncl
  - design/labs/lab.ncl
  - design/labs/lifecycle.md
  - design/plans/plan.ncl
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/plan.ncl
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/plan.ncl
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/plan.ncl
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-06/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/plan.ncl
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/plan/PLAN-10/plan.ncl
  - design/plans/plan/PLAN-11/README.md
  - design/plans/plan/PLAN-11/plan.ncl
  - design/plans/review.md
  - design/plans/teaching.ncl
  - labs
ordinal: 177000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The course currently assembles lab guidance from separate plan, delivery and assessment records. TAs need all session-specific help in the lab they open, and authors need a single place to maintain it.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The private labs root README explains independent work, questions and sampled checkpoints once. All ten labs include current student and TA views, respecting draft status.
- [x] #2 Review activity support and the five existing guides for Labs 01–04 and 07. Preserve useful advice and evidence limits in lab sources and remove redundant summaries and routine TA preparation duties.
- [x] #3 Remove design/labs/instructor and duplicate per-lab guidance imports. Keep course policies, release responsibilities and grading rules with their owners.
- [x] #4 Weekly plans and authoring docs point to the new sources. Tool and readiness reports preserve known, empty and unknown staff supply independently of student practice.
- [x] #5 Update the course pin and verify generated pages, course reports, links and public release isolation against the private revision.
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
1. Review activity support and five guides. Move interventions and evidence limits into private operations and checkpoints, with the shared routine in the root README.
2. Keep explicit staff-tools on lab schedules, retire guide imports and update reports, tests and ownership docs.
3. Regenerate and verify both views, release isolation, pin, reports and links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Private revision b7c1f05 puts session prompts and evidence limits in the exercises. Activity support describes practice conditions for curriculum analysis. Explicit staff-tools moved intact to the schedules for Labs 01–03. Inferring provision from practice would conflate missing entries with reviewed empty arrays. Exam links belong to the supervised week and defense plans, while release rehearsals stay in the course lifecycle.

Verified all ten lab and exercise views plus the public fixture. Release staging excluded private text and sources for 01, 02 and 07 and refused all seven drafts. All 468 tests and 558 subtests passed. Wiki, pinned plans, 15 report drift checks and 1,755 local link checks passed. Tool report changes are confined to staff source links and readiness changes to input revisions. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved TA interventions and evidence limits into private labs at b7c1f05 and retired duplicate guide sources. Weekly pages link to TA previews. Release rehearsals and exam rules remain course-owned. Validated both views, release isolation, staff supply, links and reports. Seven draft labs remain previews. Commits are local.
<!-- SECTION:FINAL_SUMMARY:END -->
