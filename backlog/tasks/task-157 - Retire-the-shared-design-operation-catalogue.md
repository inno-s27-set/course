---
id: TASK-157
title: Retire the shared design operation catalogue
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T08:13:30Z'
updated_date: '2026-12-23T08:16:27Z'
labels: []
dependencies: []
ordinal: 114000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Activity-local operations now carry the expected actions and evidence. Preserve the useful Lab 7 distinctions and authoring guidance.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab 7 specifies request evidence and response selection.
- [x] #2 Design and lab guides have no links to the removed catalogue and generated reviews are current.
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
Refine join and page in Lab 7, move guidance to helpers, retire OP pages and update references. Regenerate and validate design reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the operations array and moved authoring guidance to helpers. Only join and page in Lab 7 needed refinements. All design tests, drift checks and lab README checks passed. Verified 11 new links and found no live OP references. The working checkout has an uncommitted lab edit, so the pin check was also run against an isolated matching snapshot and all 11 plans passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Removed 16 OP records and regenerated reviews. Lab 7 now distinguishes event correlation from stored state and identifies the response behind the page. The course references local labs commit 1746696. Publish the private labs revision before publishing the course update.
<!-- SECTION:FINAL_SUMMARY:END -->
