---
id: TASK-101
title: Pin one private repository of self-contained labs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T13:04:12Z'
updated_date: '2026-12-22T23:58:37Z'
labels: []
dependencies:
  - TASK-100
references:
  - design/delivery/lab-lifecycle.md
  - design/software-variants/README.md
ordinal: 62000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Migrate the ten private lab sources to one optional course submodule. Each lab owns every file it ships. Preserve independent public releases and tested revisions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Preserve all ten lab trees and their source revisions, including local Lab 07 work. Verify a fresh instructor checkout and a credential-free course clone.
- [x] #2 Update path and pin checks, tests and checkout documentation. Detect mismatched weeks, missing revisions and dependencies on files outside the selected lab.
- [x] #3 Record each tested lab directory and exact private commit. Reproduce two earlier exports after the repository advances and retain each published destination and revision.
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
1. Record the agreed replacement for CDR-009 and distinguish the current checkout from the target.
2. Inventory and preserve private revisions and local work before migration. Keep the instructor guide accessible to course readers.
3. Migrate the lab trees, adapt tooling and verify isolated exports and release records.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Created private lab-01 through lab-06 and lab-08 through lab-10 with three placeholders each. Checked all 30 local exercise links, all nine new pins against pushed main branches, and default submodule skipping. The existing lab-07 pin 82daadd is six commits ahead of GitHub main 52a5084. Left that repository untouched. Placeholder revisions do not establish tested software or shared paths.

Recorded CDR-010 and updated the lifecycle and lab guide. The current ten submodules remain in place pending migration.

Migrated lab-01 through lab-10 to private inno-s27-set/labs at 3ef9438cf364416b5844d844ec649ecc851a01d1. The import message maps each directory to the original SHA. All ten Git trees matched in a fresh clone. Preserved legacy checkouts and untracked Lab 07 notes locally. One optional pin simplifies updates while each lab owns its copies. The public guide moved to labs.md. Tested the staged course tree with network protocols disabled for default labs initialization, then explicitly fetched the private pin. All 100 design tests passed including isolated instruction generation and missing-commit detection. All nine renderer checks passed after regenerating the Week 7 input digest. All 30 lab pages matched. In a disposable clone, reproduced two distinct four-file lab-07 instruction exports byte for byte after advancing the branch. The second revision was synthetic. No student releases were published or changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
One optional private repository now supplies ten self-contained directories. Verified tree identity, instructor checkout, default skipping, isolated rendering and export replay. Student publication and runtime rehearsals remain separate. TASK-102 covers selective corrections.
<!-- SECTION:FINAL_SUMMARY:END -->
