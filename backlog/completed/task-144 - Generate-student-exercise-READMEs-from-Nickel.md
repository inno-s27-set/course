---
id: TASK-144
title: Generate student exercise READMEs from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T21:50:11Z'
updated_date: '2026-12-22T22:59:39Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-143
references:
  - labs/README.md
documentation:
  - doc-6
modified_files:
  - design/AGENTS.md
  - design/delivery/lab-lifecycle.md
  - labs/README.md
  - design/helpers/render_lab_readmes.py
  - design/helpers/test_labs.py
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/events.csv
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
ordinal: 101000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Handwritten instructions can diverge from the specification and expose answers if instructor material is copied into a student release.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A documented command renders each exercise README.md deterministically beside its spec and detects stale checked-in output.
- [x] #2 Publication tests preserve student prompts, commands, evidence requests and working relative links while excluding private specs, answers, rubrics and instructor notes from student releases.
- [x] #3 A student checkout can read the generated Markdown and run the lab without Nickel or the course registry.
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
1. Reuse lab validation and render ordered student sections beside each spec, with a byte-for-byte drift check.
2. Stage a fresh student tree from checked READMEs and explicitly selected runtime files, following the existing publication guide.
3. Exercise the release in isolation, verify omissions, commands and links, and document the workflow.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reuse load_lab validation and render only student titles and ordered sections. A fresh release with individually reviewed files avoids copying private history or adjacent staff files. Authors still review student prose and additional files. All 7 test_labs.py tests passed, including missing and stale pages, exact release contents, isolated cat command and replay of the published query in SQLite. Fixture generation, --check, staging, generated Markdown lint and scoped git diff --check passed. PostgreSQL was unavailable. Existing sentence-per-line errors remain in the guides and unrelated whitespace in syllabus.md.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added and documented deterministic README generation, drift detection and standalone staging. Verified both public fixture exercises and the student-only release with seven tests. The SQL smoke test uses SQLite. Full Week 7 adoption remains TASK-147.
<!-- SECTION:FINAL_SUMMARY:END -->
