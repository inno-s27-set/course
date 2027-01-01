---
id: TASK-337
title: Migrate preserved SET handoff decisions into course records
status: Done
assignee:
  - '@codex'
created_date: '2027-01-01T13:28:36Z'
updated_date: '2027-01-01T13:35:54Z'
labels: []
dependencies: []
modified_files:
  - design/assumptions/asm/group-schedule.md
  - design/assumptions/asm/group-schedule.ncl
  - design/constraints/con/group-staffing.md
  - design/constraints/con/group-staffing.ncl
  - design/course-decisions/README.md
  - design/course-decisions/cdr/allocate-lab-time.md
  - design/course-decisions/cdr/allocate-lab-time.ncl
  - design/course-decisions/cdr/deploy-from-source.md
  - design/course-decisions/cdr/deploy-from-source.ncl
  - design/course-decisions/cdr/evaluate-supplied-repairs.md
  - design/course-decisions/cdr/evaluate-supplied-repairs.ncl
  - design/handoff.md
  - design/course-decisions/cdr/combine-assessments.md
  - design/course-decisions/cdr/combine-assessments.ncl
  - design/course-decisions/cdr/design-investigations.md
  - design/course-decisions/cdr/design-investigations.ncl
  - design/course-decisions/cdr/grade-lab-results.md
  - design/course-decisions/cdr/grade-lab-results.ncl
  - design/course-decisions/cdr/pin-lab-dependencies.md
  - design/course-decisions/cdr/pin-lab-dependencies.ncl
  - design/course-decisions/cdr/prepare-for-swp.md
  - design/course-decisions/cdr/prepare-for-swp.ncl
  - design/course-decisions/cdr/review-in-pairs.md
  - design/course-decisions/cdr/review-in-pairs.ncl
  - design/course-decisions/cdr/support-laptop-setup.md
  - design/course-decisions/cdr/support-laptop-setup.ncl
  - design/course-decisions/cdr/teach-through-problems.md
  - design/course-decisions/cdr/teach-through-problems.ncl
  - design/course-decisions/cdr/use-http-on-staging.md
  - design/course-decisions/cdr/use-http-on-staging.ncl
ordinal: 172000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The Decisions to preserve section mixes choices with limits and assumptions and may disagree with current course policy.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Map every item in the named section to a suitable course record or a documented conflict, retaining interview history and open questions.
- [x] #2 Regenerate the decision catalogue, verify links and check records against current rules.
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
Compare the named handoff section with active CDRs, constraints, plans and assessment guides. Extend matching records and create distinct CDRs for choices with their own tradeoffs. Replace the duplicate section with links, keep discrepancies visible without changing student rules, and regenerate and validate the edited catalogues.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Mapped all 14 topics from 41a55d0. Linked existing limits and distinguished the two-group TA cap from the unverified timetable. Interpreted tutorials as the format of scheduled lectures and HTTP as the staging application protocol. Preserved the grading, review, quiz and setup discrepancies in the CDRs without changing the guides.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated the handoff list to nine new and three updated CDRs and regenerated the decision, staffing and schedule records. Verified all three catalogues, 40 focused tests, 248 local and six pinned links, Nickel format, ESLint, Prettier and git diff --check. Confirmed Q179, open decisions and interview text unchanged. Skipped unrelated application tests. Course staff still need to reconcile CI and peer credit, review frequency, Lab 1 diagnostic time, Nix requirements and the status of the pass thresholds.
<!-- SECTION:FINAL_SUMMARY:END -->
