---
id: TASK-200
title: Move md-tools under nix/
status: Done
assignee: []
created_date: '2026-12-25T19:01:30Z'
updated_date: '2026-12-25T19:01:55Z'
labels: []
dependencies: []
references:
  - nix/md-tools/default.nix
  - flake.nix
  - nix/md-format-module.nix
modified_files:
  - flake.nix
  - nix/md-format-module.nix
  - nix/md-tools/default.nix
  - nix/md-tools/eslint.config.mjs
  - nix/md-tools/package.json
  - nix/md-tools/pnpm-lock.yaml
  - nix/md-tools/pnpm-workspace.yaml
  - nix/md-tools/prettier.config.mjs
type: chore
ordinal: 146000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The hermetic Markdown derivation and its pinned pnpm workspace sit in a top-level md-tools/ directory, but they are only consumed by flake.nix and nix/md-format-module.nix. Colocating them with the shared flake module under nix/ makes the Nix-owned tooling discoverable in one place. The directory contents must move together because default.nix treats its own directory as the workspace root (mdToolsSrc = ./.), and both importers must be updated; the packages.md-tools attribute name and the consumer flake interface stay unchanged.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All six md-tools files live under nix/md-tools/ and the top-level md-tools/ directory is gone
- [x] #2 flake.nix and nix/md-format-module.nix import the derivation from its new location and no live (non-history) file references the old top-level path
- [x] #3 nix flake check --no-build passes and nix build .#md-tools succeeds from the new location
- [x] #4 Targeted nix fmt -- --ci on the touched files reports 0 changed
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
1. git mv md-tools nix/md-tools
2. Update importers in flake.nix and nix/md-format-module.nix plus relative-path comments in the moved files
3. Verify flake evaluation, md-tools build, and targeted fmt
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved md-tools/ to nix/md-tools/ with git mv so history is preserved as renames; contents stay together because default.nix uses its own directory as the workspace root. Updated both importers (flake.nix, nix/md-format-module.nix) and relative-path comments in the moved files; the packages.md-tools attribute and consumer interface are unchanged, so no consumer changes are needed. Historical references in completed Backlog records and the lab-vms submodule were left untouched. Verified: nix flake check --no-build passes, nix build .#md-tools succeeds, targeted nix fmt -- --ci on touched files reports 0 changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved the hermetic Markdown derivation and pinned pnpm workspace from md-tools/ to nix/md-tools/, updated the flake.nix and nix/md-format-module.nix imports plus relative-path comments, and verified flake evaluation, the md-tools build, and targeted formatting. Attribute name and consumer interface unchanged; no follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
