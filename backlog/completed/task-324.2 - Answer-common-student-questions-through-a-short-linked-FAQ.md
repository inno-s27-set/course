---
id: TASK-324.2
title: Answer common student questions through a short linked FAQ
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T21:51:00Z'
updated_date: '2026-12-30T22:05:05Z'
labels:
  - students
  - student-views
dependencies:
  - TASK-324.1
references:
  - README.md
  - wiki/README.md
  - design/delivery/collaboration.md
  - design/assessment/assessment.md
documentation:
  - doc-29
modified_files:
  - students/README.md
  - students/faq.md
  - design/helpers/README.md
parent_task_id: TASK-324
type: docs
ordinal: 184000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A student looking for a replacement reviewer or a missed quiz rule may not know the course terminology. Give them an index in familiar words that remains useful as the handbook grows.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 students/faq.md is prominent on the student landing page and groups plain-language questions by situation with stable headings that work in browser Find and on small screens.
- [x] #2 Each entry gives a concise answer or first action and a descriptive link directly to the relevant section, released resource or official service. Include setup, an absent partner, allowed help, changed files after approval, outages, missed work, quiz revision and defense preparation.
- [x] #3 The FAQ points to the single owner for changing rules or exceptions and to the wiki for errors. It avoids unconfirmed instructions and private links. Guide owners have a documented way to update routes as pages move.
- [x] #4 A student can reach a useful answer for a blocked setup, a missing reviewer and a missed week without using the explorer.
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
1. Match recurring questions to public guidance and confirmed policy sections.
2. Add a linked FAQ, a handbook entry and route maintenance advice.
3. Check setup, reviewer and missed-week paths, all fragments and formatting.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The handbook opens with a link to 13 questions in five sections. Traced setup to wiki symptoms and TA help, partner absence to the replacement reviewer steps, and catch-up to published materials and weekly revision in plain Markdown. Linked the existing public rules to avoid copying changing thresholds. The author guide covers retargeting these links as guides move. Verified 36 relative student links and fragments, ESLint, Prettier and scoped whitespace. No generated content changed. Live Moodle and browser rendering were not tested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a searchable student FAQ, prominent handbook link and maintenance instructions. Verified navigation and formatting. Retarget existing public policy links as dedicated student guides become available.
<!-- SECTION:FINAL_SUMMARY:END -->
