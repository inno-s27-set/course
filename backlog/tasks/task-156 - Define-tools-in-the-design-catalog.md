---
id: TASK-156
title: Define tools in the design catalog
status: Done
assignee:
  - '@codex'
created_date: '2026-12-23T08:03:40Z'
updated_date: '2026-12-23T08:05:03Z'
labels: []
dependencies: []
ordinal: 113000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab preparation varies by exercise. Readers need reusable tool definitions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All tools have definitions without lab setup.
- [x] #2 Contract, pages, guides and tests agree.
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
Require descriptions, rewrite records, regenerate and verify.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reused the stack description field for all 33 entries so the renderer has one path. Lab guides own preparation. Tool record, registry and curriculum tool drift checks and 19 related tests passed. Unrelated suites skipped. Design diff passed whitespace checks, existing syllabus whitespace left alone.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Defined all 33 entries, regenerated pages, updated guides and tested rejection of missing or blank definitions and obsolete setup fields. Registry and tool coverage unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
