---
id: TASK-186
title: Enable Go to Definition for wiki term references
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T05:11:35Z'
updated_date: '2026-12-25T05:14:40Z'
labels: []
dependencies: []
modified_files:
  - design/helpers/test_registry.py
  - wiki/CONTRIBUTING.md
  - wiki/access.ncl
  - wiki/architecture.ncl
  - wiki/backend.ncl
  - wiki/browser.ncl
  - wiki/build.py
  - wiki/catalog.ncl
  - wiki/containers/storage.ncl
  - wiki/database.ncl
  - wiki/devshell.ncl
  - wiki/examples/data_loss_after_redeployment.ncl
  - wiki/examples/meal_counts.ncl
  - wiki/examples/stale_release.ncl
  - wiki/examples/unreachable_forecast.ncl
  - wiki/examples/wrong_file.ncl
  - wiki/examples/wrong_temperature.ncl
  - wiki/infrastructure.ncl
  - wiki/integration.ncl
  - wiki/networking.ncl
  - wiki/observability.ncl
  - wiki/python.ncl
  - wiki/quality.ncl
  - wiki/registry.ncl
  - wiki/shell.ncl
  - wiki/ssh.ncl
  - wiki/test_build.py
  - wiki/testing.ncl
ordinal: 114000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors need to jump from registry paths to the original term declarations in Nickel.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 NLS resolves reciprocal server references to source fields
- [x] #2 Wiki validation remains enforced and exported records and Markdown stay unchanged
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
Migrate terms to named fields and direct imports. Generate static bindings in isolation, compare against the validated catalog, then verify NLS and export parity.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Direct imports and named term fields let NLS follow paths. Temporary staging keeps stale bindings out of clean builds and checks, at the cost of extra Nickel evaluations. The catalog independently validates the published terms.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
NLS 1.16 resolved both server references and the worked example to source fields. All 19 wiki and 10 design registry tests passed. Registry export and generated pages match the previous build byte for byte. A clean rebuild passes --check. The working tree still has 22 pre-existing Markdown formatting differences from generator output, left untouched.
<!-- SECTION:FINAL_SUMMARY:END -->
