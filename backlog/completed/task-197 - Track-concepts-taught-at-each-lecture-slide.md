---
id: TASK-197
title: Track concepts taught at each lecture slide
status: Done
assignee: []
created_date: '2026-12-25T18:09:09Z'
updated_date: '2026-12-25T18:15:48Z'
labels:
  - curriculum
  - lectures
dependencies: []
modified_files:
  - design/contracts.ncl
  - design/helpers/plans.py
  - design/plans/review.md
  - design/curriculum/tools.md
  - lectures/README.md
  - lectures/lecture-07/README.md
  - lectures/lecture-07/lecture.ncl
  - lectures/lecture-07/session.ncl
  - lectures/lecture-01/session.ncl
  - lectures/lecture-02/session.ncl
  - lectures/lecture-03/session.ncl
  - lectures/lecture-04/session.ncl
  - lectures/lecture-05/session.ncl
  - lectures/lecture-06/session.ncl
  - lectures/lecture-08/session.ncl
  - lectures/lecture-09/session.ncl
  - lectures/lecture-10/session.ncl
ordinal: 143000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lectures record introduced items only at session level (introduce list), except Lecture 7 which records per-slide teaching in lecture.ncl coverage. Instructors cannot tell which concept is taught at which slide in the other nine lectures, so preparation-before-use and revision evidence cannot be traced to a slide. Add ordered per-slide teaching tracking to every lecture session, derived from the existing Lecture 7 mechanism, existing activities and focus beats; do not author new slide content beyond naming those beats.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every lecture-01..10 session exports an ordered slides list where each entry names a slide and the items taught on it with roles
- [x] #2 For lectures with an introduce list, the union of slide teaching equals that list
- [x] #3 Lecture 7 slides are derived from its existing per-slide coverage without changing its activities or minutes
- [x] #4 Validation rejects duplicate slide ids, teaches nothing on a slide unknown to the roll-up, and confirms plans still validate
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
1. Add slide (id + teaching) and slide_coverage contracts to design/contracts.ncl; use slide_coverage in lecture-07.
2. Add ordered slides to lecture-01..06,08..10 sessions from focus beats/activities; derive lecture-07 slides from material sections.
3. Validate in plans.py check_sources: unique slide ids, teaching refs/roles valid, union of slide teaching equals session introduce where present.
4. Document tracking in lectures/README.md; regenerate readiness/review outputs; run plans validation and related tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Implemented shared slide/slide_coverage contracts in design/contracts.ncl. Every lecture session now exports ordered slides [{id, teaching{item=role}}]: Lecture 7 derived from lecture.ncl per-slide coverage (18 slides, activities/minutes unchanged); Lecture 3 one slide per activity; other lectures planned slides named from existing focus beats, tagged only with their existing introduce items. Assumption: no new slide content authored beyond naming existing beats; rename planned slides when decks are authored. plans.py check_sources validates slide ids and that slide teaching rolls up to introduce (or activity teaching for Lecture 7); validate-if-present so synthetic minimal sessions in tests keep working. Regenerated design/plans/review.md (revision digests) and design/curriculum/tools.md (Lecture 7 line refs shifted by +4). Not regenerated: lecture-07 lecture.json/PDFs already stale vs lab pin before this change (only EX/ACT id drift; slide/coverage content identical).
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All ten lecture sessions export ordered per-slide teaching (id + item-to-role map) under a shared contracts.slide contract; slide teaching unions exactly to each session introduce roll-up (Lecture 7: derived from its lecture.ncl coverage, unioning to activity teaching). plans.py rejects duplicate slide ids, invalid refs/roles, and roll-up mismatches (verified with negative one-off cases). Verified: nickel export of all sessions, plans.py (11 plans), renderer checks (scope, prerequisites, briefs, coverage, revision, competencies, readiness) pass after regenerating review.md and tools.md (line-ref shifts only), test suites test_plans/test_registry/test_problems/test_readiness/test_tools/test_course_coverage/test_briefs/test_prerequisites/test_workload/test_exercises/test_format_views/test_competency_records pass, nickel format and Prettier clean. Follow-up: rename planned slide ids when decks for lectures without one are authored; lecture-07 lecture.json/PDFs remain stale vs lab pin (pre-existing).
<!-- SECTION:FINAL_SUMMARY:END -->
