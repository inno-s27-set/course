---
id: TASK-224
title: Make plan outcomes navigable by key in Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T15:35:26Z'
updated_date: '2026-12-26T15:49:00Z'
labels: []
dependencies: []
ordinal: 147000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab 07 Ctrl+Click cannot resolve dynamically generated outcome fields.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab 07 explain-count resolves to the authored definition
- [x] #2 Plan outcomes use OUT@PLAN-NN//<key> and preserve prerequisite order across reviews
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
Follow the documented type-first grammar in the registry, validators, generated reviews and tests. Verify references and NLS navigation.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Static imports merged with derived identities allow NLS to navigate directly to authored fields. Explicit teaching order preserves prerequisites and validation catches omitted definitions. The compatibility helper keeps pinned lab imports working. Verified NLS 1.16.0 textDocument/definition from lab, exercise and plan. All 11 plans, renderer drift checks, wiki and lab checks passed. Full pytest passed 220 tests and 198 subtests. The activity suite passed again with the added omitted-definition test.

Corrected the qualified ID grammar to lead with OUT@ while retaining OUT:<key> locally. Verified all 13 IDs and Week 7 HTML targets. The old spelling fails the contract regression test. All 221 tests and 198 subtests passed, as did renderer drift checks, lab README checks, wiki checks and git diff --check.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Plans 03, 04 and 07 use keyed records with OUT@PLAN-NN//<key> references. NLS resolves explain-count to PLAN-07/outcomes.ncl line 23. Generated reviews and documentation follow the same grammar. External numeric bookmarks require updating.
<!-- SECTION:FINAL_SUMMARY:END -->
