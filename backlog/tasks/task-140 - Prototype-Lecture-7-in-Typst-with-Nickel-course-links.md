---
id: TASK-140
title: Prototype Lecture 7 in Typst with Nickel course links
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T20:22:10Z'
updated_date: '2026-12-22T20:52:05Z'
labels: []
dependencies: []
modified_files:
  - lectures/lecture-07/.gitignore
  - lectures/lecture-07/README.md
  - lectures/lecture-07/build.sh
  - lectures/lecture-07/count.sql
  - lectures/lecture-07/fixture.sql
  - lectures/lecture-07/join.sql
  - lectures/lecture-07/lookup.sql
  - lectures/lecture-07/instructor.pdf
  - lectures/lecture-07/lecture.pdf
  - lectures/lecture-07/build.ncl
  - lectures/lecture-07/lecture.ncl
  - lectures/lecture-07/main.typ
  - design/curriculum/tools.md
  - design/plans/review.md
  - design/plans/plan/PLAN-007/plan.ncl
  - design/helpers/render_readiness.py
  - design/helpers/test_readiness.py
  - design/helpers/test_plans.py
  - design/helpers/test_briefs.py
ordinal: 97000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Test how the Week 7 plan can drive a usable slide deck and trace lecture content to course entities.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Typst builds a slide deck covering all six planned activities
- [x] #2 Nickel connects slides to the plan and its course entities without duplicating timing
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
Import PLAN-007 in a lecture-local Nickel record. Render its ordered activities in Typst, with prediction and reveal slides. Verify the PDF, links and example queries.

Move instructor material and student slide content to lecture.ncl. Preserve plan scheduling and generated design views. Compare the rebuilt PDFs with the originals.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Imported PLAN-007 for activity order, timing, tools and outcomes. Local concepts and principles preserve the current catalogue. Rendered and inspected both PDFs. SQL ran in SQLite, with live PostgreSQL rehearsal outstanding. Existing syllabus.md whitespace remains unrelated.

Moved the deck to lectures/lecture-07 and updated the README. Rebuilt both PDFs and verified Git lists both for addition while ignoring only lecture.json in the lecture directory.

Moved slide content, instructor prompts and examples into lecture.ncl. PLAN-007 imports prompts by activity ID for existing design reports. The build joins the schedule with the slides. Readiness now includes the lecture source. Verified identical exported plan and PDF text ignoring whitespace, 17 slides and six instructor pages. All six drift checks and seven design test suites passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Built 17 student slides and six instructor pages from the 90-minute plan. Verified slide coverage, references and SQL results. Live app and pgAdmin setup remains untested.
<!-- SECTION:FINAL_SUMMARY:END -->
