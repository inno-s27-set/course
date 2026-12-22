---
id: TASK-148
title: Migrate remaining plans and retire global exercise allocation
status: To Do
assignee: []
created_date: '2026-12-22T21:50:37Z'
updated_date: '2026-12-22T22:32:43Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-147
references:
  - design/exercises/README.md
  - design/plans/README.md
documentation:
  - doc-6
modified_files:
  - design/helpers/fixtures/lab-07/lab/lab.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/test_labs.py
  - labs/README.md
ordinal: 105000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The pilot leaves other plans, proposals and author guidance using the old ownership rules. Follow-up week design tasks need one consistent authoring model.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Remaining existing lecture and lab schedules move to their owning specs. Summary weeks and the defense retain explicit scope without inventing implementations or coverage.
- [ ] #2 Preserve proposal rationale and historical mappings, update active references and remove global EX allocation and legacy readers once no live records depend on them.
- [ ] #3 Author guidance, model diagrams and generated indexes agree. Full and course-only validation compare coverage, timing and links with the pre-migration baseline and explain any changes.
- [x] #4 Move the public lab fixture from labs/example/ to design/helpers/fixtures/ and remove the old path. Update tests, commands and documentation so course-only validation still exercises the lab contracts without private repository access.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Handle independent criterion 4 early at user request. Move the fixture, rebase imports for the temporary test checkouts and verify both layouts. Leave the migration pending TASK-147.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Moved the example to design/helpers/fixtures/lab-07 and updated the lab guide. Test copies adjust Nickel imports for pinned checkout paths. The documented validator and four lab tests passed, including equivalence of both layouts. No active references to the old path remain. Criteria 1–3 still await TASK-147.
<!-- SECTION:NOTES:END -->
