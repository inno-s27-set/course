---
id: TASK-327
title: Author lecture teaching roles and tool references with records
status: Done
assignee:
  - '@codex'
created_date: '2026-12-31T14:17:31Z'
updated_date: '2026-12-31T15:02:33Z'
labels:
  - nickel
dependencies:
  - TASK-325
references:
  - lectures/lecture-07/lecture.ncl
documentation:
  - doc-30
modified_files:
  - design/catalog-contracts.ncl
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/helpers/README.md
  - design/helpers/export.ncl
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/plans/session.ncl
  - lectures/README.md
  - lectures/lecture-01/session.ncl
  - lectures/lecture-02/session.ncl
  - lectures/lecture-03/session.ncl
  - lectures/lecture-04/session.ncl
  - lectures/lecture-05/session.ncl
  - lectures/lecture-06/session.ncl
  - lectures/lecture-08/session.ncl
  - lectures/lecture-09/session.ncl
  - lectures/lecture-10/session.ncl
  - lectures/lecture-07/README.md
  - lectures/lecture-07/build.ncl
  - lectures/lecture-07/coverage.ncl
  - lectures/lecture-07/lecture.ncl
  - design/views/tools.md
ordinal: 162000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lecture sessions and slides encode teaching targets as map keys, forcing authors to select IDs and making additional relationship metadata hard to carry.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Session introductions, mentioned and demonstrated tools and session and slide teaching relationships retain registry records and roles.
- [x] #2 Duplicate targets within one teaching map and invalid roles fail validation. Consumer maps, activity coverage and Lecture 07 slide order are preserved.
- [x] #3 Lecture authoring examples show the supported relationship form and tests cover session and slide exports.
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
1. Validate session introductions, tools and teaching arrays against canonical registry records. Check role and target uniqueness before projecting existing consumer maps.
2. Migrate sessions and Lecture 07 slide coverage and deck export. Preserve repeated roles across slides and reject conflicting roles.
3. Update authoring guides and regression tests, compare all plan and lab exports with the baseline, and check the deck, coverage and generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Canonical records remain available in session summaries, slide links and activity coverage. Validate each teaching list by target ID before mapping to roles for the export and knowledge index. Lecture 07 combines repeated identical roles across slides while retaining conflicts for validation.

72 tests and 448 subtests passed, including the slide sequence and activity coverage. Four focused tests and 18 subtests passed again after consolidating the slide contract. All 11 plans and 10 lab exports, the instructor explorer snapshot and Lecture 07 deck JSON matched the original. Scope, Nickel formatting, ESLint, Prettier and whitespace checks passed. Both PDFs compiled in a temporary directory. The checked-in instructor PDF already includes extra pgAdmin labels absent from the original and current build data. Left this pre-existing difference unchanged. Full unrelated suites were not run.

The broader drift check caught three shifted Lecture 03 source links. Regenerated the tools view and verified the three activity lines and render_tools.py --check.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated lecture teaching and tool links to validated records in all ten sessions and Lecture 07 source slides. Updated the guides, deck projection and tests while preserving exported IDs, role maps, coverage and slide order. The existing instructor PDF differs from a fresh build as noted above.
<!-- SECTION:FINAL_SUMMARY:END -->
