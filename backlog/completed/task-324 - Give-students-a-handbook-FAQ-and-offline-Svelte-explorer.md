---
id: TASK-324
title: Give students a handbook, FAQ and offline Svelte explorer
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:50:19Z'
updated_date: '2026-12-30T23:02:09Z'
labels:
  - students
  - student-views
  - curriculum
dependencies: []
references:
  - README.md
  - design/README.md
  - design/views/README.md
  - wiki/README.md
  - TASK-304
documentation:
  - doc-29
type: feature
ordinal: 182000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students currently have to follow instructor navigation to find revision, rules and opportunities to practise. Give them a direct route from the course README to everyday answers and a way to trace a skill through the semester. Keep student guidance consistent with the released labs, wiki and confirmed policy as the design evolves.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The handbook and question-led FAQ in doc-29 let students find setup, weekly work, help, submission, assessment and practice guidance on GitHub without private checkouts or JavaScript.
- [x] #2 Student views cover all eleven weeks, connect skills, knowledge, topics, tools, time and revision to public resources and distinguish learning goals, guided practice, independent work and confirmed requirements.
- [x] #3 The student Svelte and TypeScript explorer supports offline lookup by week, topic, skill and tool from the same facts as Markdown. The instructor explorer remains usable.
- [x] #4 A recorded navigation and publication review covers representative questions, policy ownership, migrated links, output drift, accessibility and exclusion of private data from every student output.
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
Deliver the handbook and FAQ first, generate cross-week guides from shared evidence, then build and verify the offline explorer. TASK-324.1 through TASK-324.16 record the individual changes and files.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The handbook keeps essential routes available without JavaScript. The explorer uses a separate public schema and shares course evidence with Markdown so practice, guidance and assessment labels agree. The instructor build remains separate. The publication review in TASK-324.16 covers ownership, migrated and pinned links, keyboard use, narrow screens, drift and private-field checks.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All 16 subtasks are complete. Students can reach the handbook, FAQ, eleven weekly guides and offline search from the course README. Integration passed 627 Python tests, 734 subtests, eight local routes without JavaScript, Svelte checks and both export and build checks. At closeout all three route tests and five offline browser tests passed again. Live GitHub and Moodle were not tested. Linked local resources require a matching checkout. Review newly authored public text for sensitive details.
<!-- SECTION:FINAL_SUMMARY:END -->
