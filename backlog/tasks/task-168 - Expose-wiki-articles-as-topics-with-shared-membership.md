---
id: TASK-168
title: Expose wiki articles as topics with shared membership
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:24Z'
updated_date: '2026-12-24T16:41:15Z'
labels:
  - wiki
dependencies: []
references:
  - wiki/catalog.ncl
documentation:
  - doc-7
modified_files:
  - wiki/catalog.ncl
  - wiki/contracts.ncl
  - wiki/build.py
  - wiki/test_build.py
  - wiki/CONTRIBUTING.md
  - wiki/containers/storage.ncl
  - wiki/containers/storage.md
  - wiki/README.md
  - wiki/registry.ncl
ordinal: 96000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Existing articles already organize knowledge. Authors need stable topic references without maintaining a second catalogue.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The topic index and Nickel registry resolve TOPIC/devshell and TOPIC/containers/storage directly from article paths. Parent and child paths can coexist.
- [x] #2 Article and section terms plus explicit shared members resolve once per topic. Tests reject unknown members and exclude incidental links.
- [x] #3 Author guidance and build tests cover stable term IDs, published anchors and independent export.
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
1. Derive topic identities, registry paths and deduplicated term membership from the existing Nickel article list. 2. Render topic navigation and explicit shared term links, preserving term routes. 3. Document authoring and test nested paths, invalid membership, stable anchors and independent export.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Nickel derives topic IDs and deduplicated membership from the manifest and article terms, including explicit members only. Leaf references remain strings. A parent with children stores its own ID in _id to avoid merging a string and a record. Adding a first child requires updating parent references, documented in CONTRIBUTING.md. The loader rejects unknown members before course consumption. The index and shared links resolve in the standalone export. Passed python3 build.py --check and all 13 wiki unit tests (including source-only checkout, export and nested registry evaluation), plus git diff --check -- wiki. Course report integration belongs to TASK-171.

Independent review verified nested topics and identified a pre-existing term-key collision with child file stems. Documented this restriction to preserve existing term paths. Compared all 57 original student anchors and registry bindings against HEAD.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added article-derived topics, explicit shared membership and index navigation. All 13 tests and build checks passed. Parent topics use _id with children and same-kind term key restrictions are documented.
<!-- SECTION:FINAL_SUMMARY:END -->
