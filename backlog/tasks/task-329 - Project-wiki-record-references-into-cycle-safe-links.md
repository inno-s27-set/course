---
id: TASK-329
title: Project wiki record references into cycle-safe links
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T14:17:33Z'
updated_date: '2026-12-31T15:00:48Z'
labels:
  - nickel
dependencies: []
references:
  - wiki/catalog.ncl
documentation:
  - doc-30
modified_files:
  - design/curriculum/prerequisites.ncl
  - wiki/CONTRIBUTING.md
  - wiki/architecture.ncl
  - wiki/build.py
  - wiki/catalog.ncl
  - wiki/containers/storage.ncl
  - wiki/contracts.ncl
  - wiki/database.ncl
  - wiki/examples/data-loss-after-redeployment.ncl
  - wiki/examples/meal-counts.ncl
  - wiki/examples/missing-minutes.ncl
  - wiki/examples/second-run.ncl
  - wiki/examples/shipping-fee.ncl
  - wiki/examples/stale-release.ncl
  - wiki/examples/unreachable-forecast.ncl
  - wiki/examples/wrong-file.ncl
  - wiki/examples/wrong-temperature.ncl
  - wiki/infrastructure.ncl
  - wiki/networking.ncl
  - wiki/python.ncl
  - wiki/quality.ncl
  - wiki/test_build.py
ordinal: 164000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Wiki articles and worked examples discard target metadata that the renderer looks up again. Reciprocal links make recursive export unsafe.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Related terms, shared members, prerequisites and example topics and terms use canonical records through validation. Unknown and wrong-kind references fail.
- [x] #2 Link projections include the needed titles, pages and anchors without expanding nested relationships. Tests render both server links, shared terms and nested topic paths.
- [x] #3 Wiki pages and registry identities remain stable, the wiki builds independently of design and wiki/CONTRIBUTING.md shows the migrated syntax.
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
1. Resolve wiki references against fresh registry bindings, keep canonical metadata in Nickel and expose finite link fields at serialization. Keep ID-based topic membership for course joins.
2. Migrate sources, render links directly, update the standalone author guide and remove the course prerequisite adapter.
3. Test canonical validation, reciprocal and nested links, registry regeneration and standalone exports. Compare pages, registry identities and course datasets.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Resolve references against fresh wiki bindings. Link records keep canonical metadata in non-exported fields, so reciprocal server links terminate at a title, page, ID and term anchor. Topic membership still exports IDs for graph joins. Validate topic paths before resolving links so stale or missing registries cannot mask input errors. The design prerequisite reader now consumes native records directly.

58 tests and 54 subtests passed, including standalone build and student export, invalid references, nested paths, shared terms, custom anchors and reciprocal links. Wiki and registry drift checks, Nickel formatting, ESLint, Prettier and git diff --check passed. All 11 plans, 10 labs and both explorer datasets matched the pre-migration baseline. The full course suite and browser checks were outside this targeted run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated wiki terms, shared members, prerequisites and worked example references to canonical records. Renderers consume finite links. Existing pages, registry identities and course exports are unchanged. The author guide now uses records and no longer links to a source file excluded from the standalone student export.
<!-- SECTION:FINAL_SUMMARY:END -->
