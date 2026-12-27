---
id: TASK-222
title: Use kebab-case course identifiers and keys
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T12:55:33Z'
updated_date: '2026-12-26T13:13:23Z'
labels: []
dependencies: []
ordinal: 145000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Use hyphens consistently across course and wiki references while retaining uppercase ID prefixes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Contracts, bindings, filenames and authored references agree on kebab-case.
- [x] #2 Generated pages and tests validate the migrated references.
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
Migrate Nickel and wiki keys, filenames and references together. Update validators and fixtures, regenerate outputs and run drift checks and tests.

Review migration edge cases, align local and qualified key validation, check generated links and rerun tests and drift checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated the shared Nickel fields, local slugs, record paths, registry and generated pages together. Preserved uppercase reference prefixes and Python, shell and database identifiers in examples. Updated local assessment, labs and lectures commits and staged their pins. Renderers, 11 plans, quizzes, lab READMEs, workload simulation and both Week 7 Typst builds passed.

Review found inconsistent slug validation, ignored legacy optional fields, a remaining lab_pin key, stale authoring guidance and broken exercise and setup links. Shared the operation contract with coverage, aligned Python checks, and regenerated the Week 10 brief. Verified 11 plans, local Markdown and HTML links, generated views, quizzes, lab READMEs, whitespace and both Week 7 decks. Workload simulation ran for plans 03, 04 and 07 and skipped the eight plans without the required routine or checkpoints.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated course and wiki identifiers to kebab-case while retaining uppercase reference prefixes. Fixed validation gaps and broken brief links. All 215 tests and 198 subtests passed. The assessment, labs and lectures commits still need publishing before sharing the course pins.
<!-- SECTION:FINAL_SUMMARY:END -->
