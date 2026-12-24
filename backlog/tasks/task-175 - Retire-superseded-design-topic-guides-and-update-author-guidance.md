---
id: TASK-175
title: Retire superseded design topic guides and update author guidance
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:56Z'
updated_date: '2026-12-24T18:48:04Z'
labels:
  - wiki
dependencies:
  - TASK-172
  - TASK-173
  - TASK-174
references:
  - design/README.md#topics-and-teaching-plans
  - wiki/CONTRIBUTING.md#writing-a-topic-article
documentation:
  - doc-7
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/glossary.md
  - design/helpers/README.md
  - design/tools/README.md
  - design/topics/README.md
  - design/topics/architecture.md
  - design/topics/backend.md
  - design/topics/browser.md
  - design/topics/concept-examples.md
  - design/topics/containers.md
  - design/topics/database.md
  - design/topics/integration.md
  - design/topics/networking.md
  - design/topics/observability.md
  - design/topics/quality.md
  - design/topics/security.md
  - design/topics/testing.md
  - wiki/CONTRIBUTING.md
ordinal: 103000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once the material has moved, parallel authoring instructions and stale guide links could recreate duplicate sources.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All eleven guides and concept-examples.md are accounted for before obsolete files are removed. No active course links or generators require the retired paths.
- [x] #2 Course and wiki guidance explain topic membership, example placement and where teaching decisions belong.
- [x] #3 Registry, coverage, student export and link checks confirm that the migration preserves teaching evidence and published wiki anchors.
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
1. Compare all eleven guides with the matching teaching plans, wiki readings and investigations. Verify all concept examples at their wiki anchors before removal.
2. Redirect author guidance and navigation, then retire the old directory and search active sources and generators.
3. Verify the pinned registry and coverage, student export, links and anchor continuity. Leave evidence for independent review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Before retirement, compared all eleven guides against their same-named design/plans files after normalizing links. Only membership lists moved out. Each plan links to its wiki article and investigation. Containers maps to containers/storage and data_loss_after_redeployment, networking to unreachable_forecast, database to meal_counts and integration to stale_release. Architecture, browser, backend and observability share wrong_temperature. Quality, security (wiki/access) and testing share wrong_file. Verified all ten concept-examples.md illustrations at the storage (writable layer, named volume, bind mount), networking (loopback, published port), database (composite key, state and history), access (authorization) and testing (oracle, measurement boundary) anchors. Some illustrations use fictional substitutes to protect assessed cases.

Removed the redundant index, guides and example catalogue after redirecting author instructions and navigation. No active course source or generator references the retired paths. The separate labs repository still has two URLs in To Do Backlog TASK-1 metadata that should point to design/plans/quality.md and design/plans/testing.md. Left the submodule untouched. Checked 286 local links in changed pages and 178 in the standalone export. All 66 published student anchors from 5dedd09 survive, including explicit IDs. All 17 wiki tests passed. No live GitHub preview.

Independent review clarified weekly competency mappings in design/README.md. Rechecked 287 changed-page links and all 2,982 local links across design, lectures and wiki in the shared workspace, including external checkouts. In an isolated clone pinned to labs 712b808, nix develop supplied PyYAML. All 120 design tests, lab README checks, wiki drift and all renderer checks passed without skips. Regeneration left registries, coverage and generated reviews unchanged. Validation logs in /tmp/task175.a7bmDW/{pinned,wiki-tests}.log.

Independent review confirmed all eleven plans and ten illustrations. Compared with the report before 5dedd09, all 84 original rows remain identical. Only three all-Unknown rows for measurement boundary under Quality were added. The student export preserves all 125 HEAD wiki anchors including contributor guidance.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired the duplicate design guides and example catalogue. Updated course and wiki guidance to distinguish membership and examples from teaching decisions and evidence. All 17 wiki tests and 120 pinned design tests passed, along with registry, coverage, export, anchor and local link checks. No live GitHub preview was run. Two references in separate labs Backlog metadata remain outside this course change.
<!-- SECTION:FINAL_SUMMARY:END -->
