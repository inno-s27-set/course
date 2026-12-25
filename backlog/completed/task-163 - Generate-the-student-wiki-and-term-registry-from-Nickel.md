---
id: TASK-163
title: Generate the student wiki and term registry from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T11:51:46Z'
updated_date: '2026-12-24T12:49:43Z'
labels:
  - wiki
dependencies: []
documentation:
  - doc-2
modified_files:
  - wiki
ordinal: 91000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students look up terms by name or symptom. Course authors need stable references to the same terms. Keep the sources in the course repository under `wiki/` and make the directory self-contained so the wiki can build without the rest of the course.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each existing wiki term has a unique stable ID, key, kind, title and definition. Duplicate identities and unknown term references fail validation.
- [x] #2 A repeatable build produces Markdown and a Nickel registry. Tests cover a title change, aliases and examples of concepts, principles and tools.
- [x] #3 Existing public paths and headings, symptom lookup and relative links still work. The complete student distribution includes guides and assets and excludes private material.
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
1. Keep each Nickel article beside its generated Markdown in `wiki/`. Maintain `CONTRIBUTING.md` by hand.
2. Validate articles and derive the term registry in Nickel. Resolve links between articles using the current sources.
3. Generate the index, guides and registry with Python. Check links and export only student-facing files.
4. Test clean builds, title changes, duplicate keys, invalid references and compatibility with existing links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The course tracks `wiki/` directly. The manifest `wiki/wiki.ncl` lists articles and assets explicitly so exports include only rendered pages, the contribution guide and declared assets.

Each term ID combines its kind, article path and local key. For example, `CONCEPT/containers/storage/bind_mount` maps to `r.concepts.containers.storage.bind_mount`. Different articles can use the same key, as the two meanings of server demonstrate. Renaming a title preserves the ID. Moving an article or changing a key or kind changes it.

Nickel contracts validate the manifest, articles, sections and terms. Lazy evaluation in `catalog.ncl` lets articles refer to each other without reading a previously generated registry. Python loads sources, renders Markdown, formats `registry.ncl` and checks links.

From `wiki/`, `python3 build.py --check` and all 10 tests in `python3 -m unittest` passed. Tests include an isolated build and export, stale registry detection and link compatibility. Live GitHub navigation and a VM walkthrough remain unverified.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The course wiki generates student Markdown and a Nickel term registry from the same articles. All 10 tests and the generated-file check passed. TASK-164 covers refreshing lab copies, TASK-165 covers course design integration and TASK-166 covers release verification.
<!-- SECTION:FINAL_SUMMARY:END -->
