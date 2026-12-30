---
id: TASK-324.16
title: Verify student routes, migrated links and safe publication
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:52:14Z'
updated_date: '2026-12-30T22:57:55Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.2
  - TASK-324.3
  - TASK-324.5
  - TASK-324.7
  - TASK-324.8
  - TASK-324.9
  - TASK-324.13
  - TASK-324.15
references:
  - README.md
  - design/AGENTS.md
  - design/helpers/README.md
  - design/curriculum/reviews/instructor-views.md
  - design/helpers/tests
documentation:
  - doc-29
modified_files:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/tests/test_public_views.py
  - design/helpers/tests/test_student_routes.py
  - design/plans/plan/PLAN-02/plan.ncl
  - design/plans/plan/PLAN-02/evidence.md
  - design/views/preparation.md
  - design/views/readiness.md
  - students/README.md
parent_task_id: TASK-324
type: chore
ordinal: 198000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A correct answer is hard to use if the FAQ opens an obsolete heading, a weekly guide needs a private checkout or an offline search disagrees with the Markdown. Check the finished routes from a student's starting point.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Record and verify routes from the course README for first setup, an absent reviewer, corrected work or an outage, a missed week, session 4 revision and a changed-case defense. Repair dead ends and direct FAQ links to the final owning sections.
- [x] #2 Check all eleven weeks and representative cross-week searches for agreement between Markdown and the offline explorer. Exercise no-JavaScript handbook use, keyboard navigation, narrow screens, missing data and offline recovery.
- [x] #3 Check links and fragments from student and staff pages, generated consumers and pinned sources affected by moves. Verify single ownership, drift checks and student use without private repositories.
- [x] #4 Publication tests cover rendered Markdown and embedded HTML data for private material. Instructor checks still pass and the author guide records regeneration, validation and any remaining limitations.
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
1. Exercise GitHub-style routes and fragments from the README, including incoming staff and pinned links. 2. Compare the published snapshot with all weekly guides, sample activities and private-field fixtures. 3. Document ownership and run Python, renderer, type and offline browser checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The Week 2 evidence line range landed on attendance after the assessment move. Use the report heading instead and regenerate evidence, preparation and the readiness digest. Preserve the pinned exam consumer via its existing staff forwarding link. Eight routes passed in offline Chromium at 320px with JavaScript disabled using Pandoc GFM HTML containing only README and student files. This checks the local publication, not live GitHub or Moodle. All eleven sections and three representative lookups agree with the embedded student data. Both builds, exports, five browser tests and Svelte checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Verified handbook routes, incoming staff and pinned links, all weekly guides, three explorer searches and private-field isolation across Markdown and embedded data. Fixed Week 2 evidence and the setup link. Documented regeneration and checks. Full Python suite passed 627 tests and 734 subtests. All five offline browser tests, eight JavaScript-disabled local routes, Svelte, both exports and builds, scope, preparation, assessment, revision, workload, readiness and scoped whitespace checks passed. Review new public prose manually and use a matching checkout for local links. Live Moodle and GitHub were outside the offline checks.
<!-- SECTION:FINAL_SUMMARY:END -->
