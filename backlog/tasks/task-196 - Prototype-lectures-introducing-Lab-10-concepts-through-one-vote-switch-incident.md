---
id: TASK-196
title: >-
  Prototype lectures introducing Lab 10 concepts through one vote-switch
  incident
status: Done
assignee: []
created_date: '2026-12-25T17:51:52Z'
updated_date: '2026-12-25T18:01:58Z'
labels:
  - curriculum
dependencies: []
documentation:
  - doc-9
modified_files:
  - design/helpers/test_plans.py
  - lectures/README.md
  - README.md
ordinal: 142000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab 10 is the hardest, independent fault-investigation and repair workshop, but lectures 01, 02, 05, 06, 08, 09 and 10 are still one-paragraph focus stubs, so design/coverage.md cannot credit earlier introduction for the competencies, concepts and tools Lab 10 assumes (TASK-191.13, PLAN-10 review). Prototype those lectures in the structured style already used by lecture-04 (problem, focus arc, introduce list, mentioned/demonstrated tools) so each week introduces its concepts through the same running example -- Ana A, Ben A, Ana switches to B in poll 17, expected 1/1, poll 18 untouched as control -- progressively ruling out one explanation per week until Lab 10 integrates them. Detailed activity schedules (lectures 03/07 style) are out of scope: stub plans have no outcomes/checks, so validate_schedule would reject activities until each plan and lab is detailed.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lectures 01, 02, 05, 06, 08, 09 and 10 session.ncl each state a problem, a 90-minute focus arc and registry introduce/tool links for the concepts Lab 10 later demands
- [x] #2 All lectures introduce concepts through the same poll-17 Ana-switch example with poll 18 as control, in week order
- [x] #3 plans.py validates all sessions and regenerated coverage shows earlier introduction for Lab 10 demands instead of unknown
- [x] #4 Relevant renderer drift checks and helper tests pass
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
1. Map Lab 10 demands (PLAN-10 review, coverage.md) to first-introduction weeks 01-09 using the poll-17 Ana switch as the single example
2. Rewrite lectures 01, 02, 05, 06, 08, 09, 10 session.ncl in the lecture-04 pattern (problem, focus, introduce, tools)
3. Validate with plans.py, regenerate coverage/prerequisites/revision/scope/tools/briefs and run drift checks + helper tests
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Prototyped lectures 01,02,05,06,08,09,10 in lecture-04 style (problem, 90-min focus arc, introduce/tool registry links) around one poll-17 Ana A-to-B incident with poll 18 as control; added lectures/README.md thread map. plans.py validated 11 plans and all renderers regenerated (coverage OK paths 1->6; several Week 10 demands now earlier-introduced). Detailed activity schedules remain out of scope until stub plans/labs gain outcomes and checks.

test_plans initially failed test_topic_evidence_and_gaps because Week 1 now legitimately has teaching links; updated that assertion to expect Lecture exposure for PLAN-01. Full test_plans then passed (38 tests); test_prerequisites, test_tools, test_briefs, test_readiness, test_course_coverage, test_exercises and test_problems also passed. All renderer --check drift passes. Coverage: 6 OK paths (was 1); remaining unknown paths are mostly timing-unknown authored demands and uncatalogued items, not confirmed gaps.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Prototyped lectures 01, 02, 05, 06, 08, 09 and 10 in the lecture-04 style (problem, 90-minute focus arc, registry introduce/tool links), all through one poll-17 Ana A-to-B incident with poll 18 as control, so Lab 10 concepts are introduced in week order before independent use. Added lectures/README.md thread map and regenerated scope, prerequisites, coverage, revision, tools, briefs and readiness outputs. Verified: plans.py validates 11 plans, all renderer drift checks pass, and test_plans (38), test_prerequisites, test_tools, test_briefs, test_readiness, test_course_coverage, test_exercises, test_problems pass. Coverage OK paths rose from 1 to 6; most paths remain unknown due to timing-unknown authored demands, not confirmed gaps. Follow-up: detailed activity schedules still need per-week outcomes/checks and non-draft labs. Changes are uncommitted.
<!-- SECTION:FINAL_SUMMARY:END -->
