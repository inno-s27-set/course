---
id: TASK-150
title: Specify design concepts in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T22:14:25Z'
updated_date: '2026-12-22T22:17:52Z'
labels: []
dependencies: []
ordinal: 107000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Give concept authors the same checked source workflow as competencies while preserving existing course links.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All ten concepts export against a shared contract.
- [x] #2 Markdown records and index regenerate and pass drift checks with unchanged registry bindings.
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
Follow the competency catalog pattern, migrate ten definitions and examples, generate pages and index, then verify drift, registry and design tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Shared catalog validation with competencies to keep source, key and link checks consistent. Kept Markdown outputs for existing consumers. Compared all definitions, examples and links with HEAD.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated all ten concepts to checked Nickel sources and documented regeneration. All nine renderer drift checks and 91 helper tests passed. Registry bindings are unchanged. No outstanding follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
