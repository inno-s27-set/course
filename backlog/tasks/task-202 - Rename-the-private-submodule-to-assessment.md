---
id: TASK-202
title: Rename the private submodule to assessment
status: Done
assignee: []
created_date: '2026-12-25T19:38:10Z'
updated_date: '2026-12-25T19:38:56Z'
labels: []
dependencies: []
modified_files:
  - .gitmodules
  - assessment
  - design/README.md
  - design/coverage.md
  - design/curriculum/reviews/PLAN-01.ncl
  - design/curriculum/reviews/PLAN-02.ncl
  - design/curriculum/reviews/PLAN-03.ncl
  - design/curriculum/reviews/PLAN-04.ncl
  - design/curriculum/reviews/PLAN-05.ncl
  - design/curriculum/reviews/PLAN-06.ncl
  - design/curriculum/reviews/PLAN-07.ncl
  - design/curriculum/reviews/PLAN-08.ncl
  - design/curriculum/reviews/PLAN-09.ncl
  - design/curriculum/reviews/PLAN-10.ncl
  - design/curriculum/reviews/PLAN-11.ncl
  - design/helpers/render_revision.py
  - design/helpers/test_exercises.py
  - nix/modules/course-format.nix
ordinal: 148000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The instructor submodule at private/ holds unreleased assessment content (exam.md and quizzes with keys and variants), so the name private describes visibility rather than contents and makes the checkout path read as generic temporary material. Rename the course submodule name and path to assessment so the path matches what it holds. The GitHub repository inno-s27-set/private is unchanged in this task: no assessment repository exists yet, so the remote URL stays and only the local submodule name and path move. Historical backlog records that mention the old path are left as history.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course pins submodule assessment at assessment/ with update=none, and git submodule update --init --checkout -- assessment checks out the pin
- [x] #2 No tracked course file outside backlog/ references the old private/ submodule path; generated coverage uses assessment/ source labels
- [x] #3 Revision tables still exclude assessment submodule sources without excluding public design/assessment/ sources
- [x] #4 Submodule README quiz command uses assessment/quizzes/render.py, its fix commit is pushed to the remote, and the course pin points at that reachable commit
- [x] #5 Renderer drift checks for coverage and revision and the exercised helper tests pass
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
1. git mv private to assessment; rename the submodule section in .gitmodules and .git/config and sync the URL.
2. Update references in design/README.md, curriculum review source labels, render_revision.py, test_exercises.py and the md-format excludes; regenerate coverage and revision outputs.
3. Fix the quiz render command in the submodule README, commit and push there, then stage the new pin in the course.
4. Verify submodule checkout, renderer drift checks and helper tests, and search for stale private/ path references outside backlog/.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved the checkout with git mv and renamed the submodule section; remote URL inno-s27-set/private.git kept because renaming the GitHub repo was out of scope and no assessment repo exists. Anchored the render_revision.py filter to source.startswith(assessment/) after a substring match also matched public design/assessment/ sources and dropped two revision rows. Assessment README fix committed there as 8fbe9f4 and pushed before staging the course pin.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Renamed the course submodule from private to assessment (.gitmodules name/path, git mv, update=none preserved) and updated design/README.md, PLAN-01 to PLAN-11 review source labels, render_revision.py (anchored to assessment/ so public design/assessment/ sources stay included), test_exercises.py and the md-format exclude; regenerated design/coverage.md with revision.md behaviour unchanged. Fixed the quiz command in the submodule README (commit 8fbe9f4, pushed to inno-s27-set/private before pinning it here). Verified: git submodule update --init --checkout -- assessment checks out 8fbe9f4 matching remote HEAD, render_coverage.py --check and render_revision.py --check pass, test_exercises.py (14) and test_course_coverage.py (12) pass, and no tracked file outside backlog/ references the old private/ submodule path (only a synthetic ../private/example.md target in wiki/test_build.py remains). Limitations: the GitHub repository was not renamed, so the URL is still inno-s27-set/private.git (rename there is a follow-up if wanted); assessment/quizzes/render.py --check fails on a pre-existing missing design/curriculum/competencies.toml, unrelated to this rename; historical backlog records were left unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
