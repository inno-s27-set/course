---
id: TASK-281
title: Generate private TA guides alongside student lab and exercise READMEs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T21:15:35Z'
updated_date: '2026-12-28T21:37:59Z'
labels:
  - labs
  - nickel
dependencies:
  - TASK-280
references:
  - design/helpers/labs.py
documentation:
  - doc-20
modified_files:
  - design/helpers/fixtures/lab-07/README.md
  - design/helpers/fixtures/lab-07/TA.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/TA.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/TA.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/render/render_lab_readmes.py
  - design/helpers/tests/test_labs.py
  - design/labs/README.md
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/labs/lifecycle.md
  - labs
  - nix/modules/course-format.nix
ordinal: 176000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TAs need to follow the page a student sees while consulting private help and checkpoint answers. The private checkout should provide both views without requiring access to course reports.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Generate README.md and TA.md at lab and exercise level from shared sources. Preserve setup, deployment, recovery and navigation, with timings and checkpoint links in the TA overview.
- [x] #2 Exercise pages place guidance before and troubleshooting after each operation. TA pages interleave labelled private callouts, expected results and the ordered checkpoint guidance from doc-20.
- [x] #3 Both views end eligible exercises with an autochecker reminder derived from explicit eligibility. Checkpoint-only and ineligible exercises receive none.
- [x] #4 Tests cover stale pages, drafts, relative links and release staging. Student previews and staged releases contain no private text, links or TA files at any depth.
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
1. Preserve lab introductions, setup, recovery and navigation in shared Nickel sources and add explicit exercise autochecker eligibility.
2. Render both student and TA pages, keeping operation support and checkpoint answers audience-specific. Check both views for drift and stage public pages only.
3. Update authoring docs and fixtures, regenerate all labs and verify links, drafts, eligibility and release isolation.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The lab overview keeps setup and closing Markdown in lab.ncl while exercise titles, links and timings come from the schedule. Both views are checked for drift. Student pages are built from public fields and staged without source notices. Reviewed extras cannot include TA.md at any depth, and Markdown is checked for private references and TA callouts. The renderer owns generated formatting because the Markdown linter treats GitHub alerts as undefined link references.

Explicit autochecker-eligible = true is the only trigger. No private exercise had a confirmed assignment, so only the fixture opts in. Unlinked private operations remain ordered before the next linked attempt or checkpoint. TASK-282 owns the teaching-content migration. Private lab commit 287ebe2 contains the ten overviews and 48 guides.

Passed 137 tests and 102 subtests across test_labs, test_tally, test_revision_release, test_check_rendering, test_operation_checks and plans/test_activities. Verified the fixture with --check and all ten private labs in isolated checkouts. Checked 330 local links across 96 private pages, scoped nix fmt and whitespace checks. The full course suite was not run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated shared student and TA pages and guarded student releases against private files, links and callouts. Added explicit submission eligibility, authoring guidance and fixture coverage. All targeted checks passed. The private labs revision is local. TASK-282 covers further guidance migration and the final course pin.
<!-- SECTION:FINAL_SUMMARY:END -->
