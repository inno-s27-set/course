---
id: TASK-104
title: Publish a connected student reference in inno-s27-set/wiki
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:20:28Z'
updated_date: '2026-12-21T20:28:39Z'
labels: []
dependencies: []
references:
  - design/topics/README.md
  - design/delivery/reference.md
documentation:
  - doc-2
ordinal: 65000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need reusable explanations, examples and troubleshooting across lab releases. A public Markdown repository lets instructors improve these independently of the application.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The public wiki README offers concept and symptom indexes usable before lab setup.
- [x] #2 A worked devShell example links shell sessions and PATH and shows how to interpret command lookup results.
- [x] #3 Searching for Permission denied (publickey) leads to a tested diagnostic step.
- [x] #4 Pilot commands, links, headings and assets are verified and contributors have guidance on preserving existing URLs.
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
1. Prepare a standalone Markdown wiki with linked concept and symptom indexes, using the observability lab devShell and course VM SSH settings.
2. Exercise command lookup in the locked lab shell and SSH configuration checks with a disposable alias. Check relative links, anchors, assets and URL guidance.
3. Publish only reviewed wiki files to inno-s27-set/wiki and verify public access. Leave pinning and lab integration to TASK-105 and TASK-106.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Published https://github.com/inno-s27-set/wiki/commit/41732ac9a9aa0067c6a5aa05ea519e839871cb4d (README.md, devshell.md, shell.md, ssh.md, CONTRIBUTING.md). Standalone relative Markdown works before setup. Used uv from the locked observability fixture because the VM already provides it. A one-command Bash lookup selected the pinned uv 0.13.10 between two user paths, while interactive startup selected personal uv 0.10.6. Tested missing PATH lookup, exit and version checks on Linux with the lab flake, without booting a guest. Tested ssh -G with matching and wrong aliases in an isolated config. This checks configuration without a live login.

Confirmed public main and matching anonymous clone. Lychee passed 17/17 links with fragments. Checked every target against GitHub-rendered HTML, including the exact SSH error route. No images, other assets or generated files. Staged whitespace check passed. Contributor guidance retains old paths and headings.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published and verified the public SET reference with linked concept and symptom indexes, a worked devShell comparison, SSH diagnostics and URL preservation guidance. Checks used the locked fixture and local SSH configuration. Instructor pinning and a student lab pilot remain separate in TASK-105 and TASK-106.
<!-- SECTION:FINAL_SUMMARY:END -->
