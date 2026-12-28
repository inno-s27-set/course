---
id: TASK-270
title: Make the course README an instructor guide
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T05:34:52Z'
updated_date: '2026-12-28T05:39:26Z'
labels: []
dependencies: []
modified_files:
  - README.md
ordinal: 165000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need a starting point for preparing sessions and sharing materials.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Instructors can find teaching plans, briefs and readiness checks.
- [x] #2 Publication and authoring guidance is separate from preparation.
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
Use weekly plans as the entry point, distinguish draft content from published resources and verify links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept weekly resources visible and collapsed formatter integration details to preserve setup instructions. Verified all nine local links including the syllabus anchor, release convention against the decision, nix fmt README.md and git diff --check -- README.md. Live GitHub access untested.

Revised the audience after instructor feedback. Verified weekly navigation against Week 1 and checked all 14 local links, nix fmt README.md and git diff --check -- README.md. Live GitHub links untested.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The README guides instructors through preparation, publication and editing. It describes the draft teaching sequence without assigning SWP teamwork to SET. Local checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
