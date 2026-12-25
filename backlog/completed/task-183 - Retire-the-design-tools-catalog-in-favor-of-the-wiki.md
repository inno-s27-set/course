---
id: TASK-183
title: Retire the design tools catalog in favor of the wiki
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T21:36:39Z'
updated_date: '2026-12-24T21:41:52Z'
labels: []
dependencies: []
ordinal: 111000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course authors need one place to maintain tool guidance while planning weekly activities.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Design and its checks no longer depend on a separate tool inventory.
- [x] #2 Weekly tool information remains accessible and wiki links resolve.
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
Move definitions to wiki tool sections, reuse course_term and existing flat bindings, update checks and links, regenerate and verify reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The wiki now owns all 33 tool definitions. Keeping the flat r.tools keys avoids changes to private lab sources. Wiki path IDs replace numeric IDs. Tool use remains separate from concept and principle coverage. Verified 33 matching keys, 233 links and unchanged weekly summary and warnings. Wiki tests and all review drift checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired design/tools and its generator. Wiki definitions now feed plans and tool exposure through the existing registry keys. All current design and wiki tests, review drift checks and 233 link checks passed. External references to numeric IDs or deleted pages must use the wiki paths.
<!-- SECTION:FINAL_SUMMARY:END -->
