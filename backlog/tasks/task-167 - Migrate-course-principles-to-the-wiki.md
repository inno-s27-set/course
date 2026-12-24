---
id: TASK-167
title: Migrate course principles to the wiki
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T14:41:58Z'
updated_date: '2026-12-24T14:48:49Z'
labels: []
dependencies: []
ordinal: 95000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Give principles the same wiki source of truth as concepts.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All five claims are published and their course references resolve.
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
Move claims into existing wiki articles, derive the course registry and links from wiki IDs, regenerate and test.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Used course_term for both kinds and kept the old paths as teaching notes for pinned labs. Generated reviews include existing Week 7 lab drift. Wiki and design tests, renderer checks and 196 link checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published all five principles under canonical wiki IDs, updated course references and preserved existing Nickel binding names. All documented design checks and wiki tests passed.
<!-- SECTION:FINAL_SUMMARY:END -->
