---
id: TASK-201
title: Move flake formatting code into nix/modules/
status: Done
assignee: []
created_date: '2026-12-25T19:03:31Z'
updated_date: '2026-12-25T19:29:04Z'
labels: []
dependencies: []
modified_files:
  - flake.nix
  - nix/modules/md-format.nix
  - nix/modules/course-format.nix
  - nix/md-tools/default.nix
  - README.md
  - eslint.config.mjs
  - .vscode/eslint/.gitignore
  - backlog/TODO.md
ordinal: 147000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
flake.nix carried most of the course formatting wiring (dogfood mdFormat config, nixfmt/Nickel formatters, the format-course wrapper for the labs submodule, and packages.md-tools) plus long explanatory comments, while the reusable Markdown module already lived under nix/. Moved nix/md-format-module.nix to nix/modules/md-format.nix and the course-local formatting code and its comments into nix/modules/course-format.nix. flake.nix keeps the description, inputs/pins, the flake-parts outputs skeleton (systems/imports/flakeModules), and — per maintainer decision during implementation — the devShell. The consumer interface (flakeModules.default, packages.md-tools/md-format/md-lint/md-shell-hook, mdFormat options) and evaluated outputs stay unchanged; consumers import by output attribute, not file path, so no consumer changes are needed.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 flake.nix keeps only description, inputs, outputs skeleton and the devShell; all other formatting code and its comments live under nix/modules/
- [x] #2 nix/modules/md-format.nix is the former nix/md-format-module.nix (git mv) and nix/modules/course-format.nix holds the course-local dogfood config, formatters, wrapper and packages.md-tools
- [x] #3 Evaluated outputs are unchanged: built packages/formatter/devShell contents match the pre-move baseline modulo store hashes, and consumer-style import via flakeModules.default still works
- [x] #4 nix flake check --no-build --all-systems passes and nix fmt -- --ci on touched files reports 0 changed; no live file references the old nix/md-format-module.nix path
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
1. Capture baseline drvPaths for all packages/formatter/devShell across systems
2. git mv nix/md-format-module.nix to nix/modules/md-format.nix; fix ../md-tools import and path comments
3. Extract course-local perSystem + mdFormat dogfood from flake.nix into nix/modules/course-format.nix (factory over inputs, mirroring md-format)
4. Slim flake.nix to description/inputs/outputs skeleton; update live path references (README, eslint shim, .vscode/eslint/.gitignore, md-tools comments)
5. Verify: drvPaths identical to baseline, nix flake check --no-build, nix fmt -- --ci on touched files, consumer import smoke
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved nix/md-format-module.nix to nix/modules/md-format.nix (git mv; ../md-tools import fixed) and extracted the course-local dogfood mdFormat config, nixfmt/Nickel formatters, format-course wrapper and packages.md-tools from flake.nix into nix/modules/course-format.nix (factory over inputs, mirroring md-format). Per maintainer decision the devShell stays in flake.nix and now uses config.packages.md-tools instead of a local mdTools import. Updated live path references in README, eslint.config.mjs, .vscode/eslint/.gitignore, nix/md-tools/default.nix comments and the backlog TODO entry; historical backlog records and the lab-vms submodule copy were left untouched. Verification: nix flake check --no-build --all-systems passes; built md-tools/md-format/md-lint/md-shell-hook/md-eslint-config/formatter/devShell outputs match a HEAD worktree baseline modulo store hashes (devShell differs only in its frandom-seed); nix fmt -- --ci on the six touched files reports 0 changed. Full nix flake check (with build) fails its treefmt check on 19 pre-existing design/ and wiki/ files — reproduced identically on unmodified HEAD, so unrelated to this change.

Consumer-import smoke: a from-scratch consumer lock was abandoned after repeated GitHub API rate-limit (403) delays resolving branch inputs and NAR-hash mismatches from editing the course tree mid-lock. Offline equivalent instead: builtins.getFlake of a frozen snapshot of the staged tree evaluates flakeModules.default to a lambda (0.15s), and it is the identical factory expression (import ./nix/modules/md-format.nix inputs) that the course flake itself imports and that nix flake check --no-build evaluates in ~5s, so the consumer interface is unchanged.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved nix/md-format-module.nix to nix/modules/md-format.nix (git mv) and extracted the course-local formatting wiring (dogfood mdFormat config/excludes, nixfmt + Nickel formatters, format-course wrapper, packages.md-tools) from flake.nix into nix/modules/course-format.nix, with their comments. flake.nix keeps description, inputs/pins, outputs skeleton and the devShell (maintainer decision; it now uses config.packages.md-tools). Updated live path references in README, eslint shim, .vscode/eslint/.gitignore, md-tools comments and the backlog TODO entry; historical records and the lab-vms submodule were left untouched. Verified: nix flake check --no-build --all-systems passes; built md-tools/md-format/md-lint/md-shell-hook/md-eslint-config/formatter/devShell outputs match a HEAD-worktree baseline modulo store hashes; nix fmt -- --ci on touched files reports 0 changed; flakeModules.default evaluates offline. Limitations: a from-scratch consumer flake.lock smoke was abandoned due to GitHub API rate limiting (interface itself is unchanged and exercised internally), and full nix flake check still fails its treefmt check on 19 pre-existing design/ and wiki/ files, reproduced identically on unmodified HEAD.
<!-- SECTION:FINAL_SUMMARY:END -->
