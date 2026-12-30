---
id: TASK-324.16
title: Verify student routes, migrated links and safe publication
status: To Do
assignee: []
created_date: '2026-12-30T21:52:14Z'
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
- [ ] #1 Record and verify routes from the course README for first setup, an absent reviewer, corrected work or an outage, a missed week, session 4 revision and a changed-case defense. Repair dead ends and direct FAQ links to the final owning sections.
- [ ] #2 Check all eleven weeks and representative cross-week searches for agreement between Markdown and the offline explorer. Exercise no-JavaScript handbook use, keyboard navigation, narrow screens, missing data and offline recovery.
- [ ] #3 Check links and fragments from student and staff pages, generated consumers and pinned sources affected by moves. Verify single ownership, drift checks and student use without private repositories.
- [ ] #4 Publication tests cover rendered Markdown and embedded HTML data for private material. Instructor checks still pass and the author guide records regeneration, validation and any remaining limitations.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
