---
id: TASK-170
title: Publish worked investigations across wiki topics
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:35Z'
updated_date: '2026-12-24T16:49:41Z'
labels:
  - wiki
dependencies:
  - TASK-168
references:
  - wiki/wiki.ncl
documentation:
  - doc-7
modified_files:
  - design/helpers/test_registry.py
  - wiki/CONTRIBUTING.md
  - wiki/README.md
  - wiki/build.py
  - wiki/catalog.ncl
  - wiki/containers/storage.md
  - wiki/contracts.ncl
  - wiki/database.md
  - wiki/registry.ncl
  - wiki/test_build.py
  - wiki/wiki.ncl
  - wiki/examples/README.md
  - wiki/examples/data_loss_after_redeployment.md
  - wiki/examples/data_loss_after_redeployment.ncl
ordinal: 98000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A single investigation may span several subjects. Students need to find it from each relevant article and follow its evidence back to the underlying terms.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 EXAMPLE/data_loss_after_redeployment resolves as r.examples.data_loss_after_redeployment and demonstrates prediction, evidence, limits and verification across multiple topics.
- [x] #2 The example index and reciprocal topic and term links resolve in a standalone student export. Examples do not become topics.
- [x] #3 Tests reject broken references. Author guidance shows how to link topics, concepts and principles without exposing lab answers.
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
1. Register standalone example sources separately, derive EXAMPLE IDs and validate topic and term references against the live Nickel catalog.
2. Render an example index, investigation pages and reciprocal links from topics and term definitions without changing membership. Write the fictional redeployment investigation and author guidance.
3. Regenerate the wiki and test invalid references, standalone export, registry identity and navigation.

4. Keep referenced terms intact when creating a duplicate concept in the design registry test fixture and rerun the registry suite.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Registered examples separately so their path-based registry entries and explicit links never change topic membership. The greenhouse investigation connects container storage and database keys. Generated the example index, links back from topic pages and cited definitions, and documented authoring. The renderer checks reference kinds and existence before export. Verified python3 build.py --check and all 17 wiki unit tests including standalone export, invalid references, registry resolution and unchanged membership. git diff --check passed for wiki. Ran the published SQL against disposable SQLite files with fresh read-only connections and confirmed basil, no rows, then basil. The deployment observations are fictional and no live Docker deployment was run.

Review caught a fixture that renamed composite_key, now referenced from the investigation. The test adds a duplicate course concept instead so it exercises the intended duplicate-key error with all existing references intact. All 8 tests passed with nix develop -c python3 -B design/helpers/test_registry.py and git diff --check passed for the fixture.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the standalone greenhouse investigation with reciprocal topic and term links. Verified 17 wiki tests, the SQL in SQLite and all 8 design registry tests after fixing a fixture identified by review. Docker observations are fictional.
<!-- SECTION:FINAL_SUMMARY:END -->
