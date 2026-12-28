---
id: TASK-278
title: Centralize wiki term contracts on topics
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T19:58:23Z'
updated_date: '2026-12-28T19:59:48Z'
labels: []
dependencies: []
modified_files:
  - design/helpers/README.md
  - design/helpers/tests/test_navigation.py
  - design/helpers/tests/test_registry.py
  - wiki/CONTRIBUTING.md
  - wiki/access.ncl
  - wiki/architecture.ncl
  - wiki/backend.ncl
  - wiki/browser.ncl
  - wiki/containers/storage.ncl
  - wiki/contracts.ncl
  - wiki/database.ncl
  - wiki/devshell.ncl
  - wiki/evidence.ncl
  - wiki/experiments.ncl
  - wiki/infrastructure.ncl
  - wiki/integration.ncl
  - wiki/investigation.ncl
  - wiki/networking.ncl
  - wiki/observability.ncl
  - wiki/patches.ncl
  - wiki/python.ncl
  - wiki/quality.ncl
  - wiki/repairs.ncl
  - wiki/requirements.ncl
  - wiki/shell.ncl
  - wiki/ssh.ncl
  - wiki/test_build.py
  - wiki/testing.ncl
ordinal: 173000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reduce repeated annotations while preserving TASK-276 navigation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Identical registry exports with Topic validation
- [x] #2 Direct source navigation and documented field hover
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
Migrate topic records and fixtures, test nls and compare exports.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Topic applies the source contract and generates keys and IDs for each group. An open source contract allows page metadata on devshell while Article checks published fields. Avoided generated annotations that give two navigation targets. Updated both guides and fixtures. Focused wiki, registry and navigation runs passed 35 tests and 50 subtests. Both generation checks passed. Full course suite skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated 22 topics. Both Nickel registry exports match HEAD byte for byte. nls 1.16 navigates directly to shell-session and shows docs for concept definition and tool title. The term itself shows Dyn.
<!-- SECTION:FINAL_SUMMARY:END -->
