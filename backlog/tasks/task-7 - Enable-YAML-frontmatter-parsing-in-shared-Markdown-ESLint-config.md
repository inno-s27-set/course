---
id: TASK-7
title: Enable YAML frontmatter parsing in shared Markdown ESLint config
status: To Do
assignee: []
created_date: '2026-12-18T15:42:21Z'
labels:
  - md-format
  - frontmatter
dependencies: []
references:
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
- [ ] #1 md-tools ESLint config enables frontmatter yaml parsing for markdown/gfm files
- [ ] #2 Formatting a fixture with block YAML frontmatter (scalar keys, a folded status_note containing Markdown links, and dash lists) leaves the frontmatter unchanged and passes lint
- [ ] #3 Files without frontmatter lint and format exactly as before
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
