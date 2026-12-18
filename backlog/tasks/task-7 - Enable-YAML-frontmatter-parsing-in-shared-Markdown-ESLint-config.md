---
id: TASK-7
title: Enable YAML frontmatter parsing in shared Markdown ESLint config
status: Done
assignee:
  - '@opencode'
created_date: '2026-12-18T15:42:21Z'
updated_date: '2026-12-18T15:57:56Z'
labels:
  - md-format
  - frontmatter
dependencies: []
references:
  - md-tools/eslint.config.mjs
modified_files:
  - md-tools/eslint.config.mjs
priority: medium
type: enhancement
ordinal: 7000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The shared md-format pipeline cannot handle YAML frontmatter today: md-tools/eslint.config.mjs selects markdown/gfm but never enables the opt-in frontmatter parser option (default false in @eslint/markdown), so frontmatter is parsed as prose. A Debugging Gym pilot showed sentences-per-line joining YAML lines and corrupting block frontmatter, and flow-style lists tripping markdown/no-missing-label-refs. Enable languageOptions.frontmatter yaml for the gfm block and make sure the sentences-per-line fork ignores yaml nodes, without changing lint results for files that have no frontmatter.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 md-tools ESLint config enables frontmatter yaml parsing for markdown/gfm files
- [x] #2 Formatting a fixture with block YAML frontmatter (scalar keys, a folded status_note containing Markdown links, and dash lists) leaves the frontmatter unchanged and passes lint
- [x] #3 Files without frontmatter lint and format exactly as before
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
1. Enable frontmatter yaml in md-tools/eslint.config.mjs for markdown/gfm.
2. Verify a block-YAML fixture (folded status_note with links, dash lists) survives the ESLint/Prettier pipeline unchanged and passes lint.
3. Verify a no-frontmatter file lints/formats as before.
4. Run nix fmt on the course tree (excluding unrelated dirty files) and record evidence.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Enabled languageOptions.frontmatter yaml for markdown/gfm in md-tools/eslint.config.mjs. The sentences-per-line fork only visits paragraph nodes, so frontmatter parses as a yaml node and needs no fork change. Verified with the built inno-md-format-treefmt formatter: a temporary block-YAML fixture (scalar keys, folded status_note with a Markdown link, dash lists for components and traces_to) passed the ESLint/Prettier/ESLint pipeline byte-identical (exit 0, empty diff). A no-frontmatter control file still had its wrapped sentence joined and its two-sentence line split, and README.md lints clean. Fixtures were temporary and deleted after verification. nix fmt on the edited config reports 0 changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Enabled YAML frontmatter parsing (languageOptions.frontmatter: yaml) for markdown/gfm in the shared md-tools ESLint config, so block frontmatter is a yaml node the sentences-per-line paragraph rules never visit instead of prose they corrupt by joining lines. Verified with the hermetically built formatter: a block-YAML fixture with folded linked status_note and dash lists survives the pipeline byte-identical, a no-frontmatter control formats exactly as before, and course README.md lints clean. Consumers pick the fix up by bumping their md-format flake pin; no sentences-per-line fork change was needed.
<!-- SECTION:FINAL_SUMMARY:END -->
