---
id: TASK-275
title: >-
  Migrate ordered Nickel collections to plural records and matching -order
  fields
status: Done
assignee:
  - '@codex'
created_date: '2026-12-28T17:49:01Z'
updated_date: '2026-12-28T18:21:03Z'
labels: []
dependencies: []
references:
  - design/contracts.ncl
  - design/labs/exercise.ncl
  - design/assessment/quiz.ncl
  - design/competencies/competency.ncl
ordinal: 170000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course authors need predictable named access, field documentation and strict validation while renderers consume ordered data. Keeping order metadata beside each collection allows a uniform member contract and avoids the nested _order workaround. TASK-230 covers the separate introduction of keyed final assessment criteria.

### Example from lab 02, exercise 04

This excerpt shows the proposed authoring format. Unrelated fields are omitted.

```nickel
{
  activities-order = ["staging"],
  activities = {
    staging = {
      minutes = 30,
      task = "Compare the laptop responses before and after deploying the merge to the VM.",
      # Other activity fields omitted.
      operations-order = ["staging"],
      operations = {
        staging = {
          action = "Compare the laptop responses before and after deploying the merge to the VM.",
          result = "The stale build sends both links to 18 and the tested merge restores 17 without changing 18.",
          # Other operation fields omitted.
        },
      },
    },
  },
}
```

With the exercise imported as `ex`, Ctrl+click the final `staging` in `ex.activities.staging.operations.staging` to open the operation. Hover over `action` in its definition to see the field documentation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Lab and lecture activities, learning and assessment operations, checkpoint and quiz checks, and competency indicators use activities, operations, checks and indicators with matching plural <collection>-order fields immediately above their records when explicit.
- [x] #2 Authors supply literal named members and order lists without per-member annotations, scheduling boilerplate or derived arrays. Preserve the alphabetical default for indicators.
- [x] #3 Concrete closed member contracts reject unexpected, missing required and mistyped fields. Tests cover duplicate, missing and unknown order keys and required order lists.
- [x] #4 Update Nickel callers and verify with NLS that authored fields show documentation and Ctrl+click on the operation key in ex.activities.staging.operations.staging opens its definition in lab 02 exercise 04.
- [x] #5 Derive ordered arrays at the export boundary where consumers expect them. Regression tests preserve standalone and scheduled IDs, ordering, exported data and generated views.
- [x] #6 Update authoring documentation, fixtures and tests, and retire superseded prototype code and obsolete field names from authored sources.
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
1. Capture exports and trace Nickel and Python consumers.
2. Migrate records, shared contracts, ID derivation and export conversion together.
3. Update fixtures, docs and negative tests. Verify NLS, compare exports and run tests and renderer checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated the course and all three private submodules. The course index pins labs 73a898c, lectures b0141f4 and assessment f185ec4 locally. Closed dictionary member contracts preserve editor documentation and derive identities from keys. The Python JSON loader projects arrays for renderers, and the lecture build projects its own arrays. Compared 100 exports against the originals, equal after the indicators-order rename. NLS hover showed action documentation and definition resolved to the inner staging key at line 69 in lab 02 exercise 04.

Handoff requested by the user on 2026-12-28. Keep In Progress until the final test run is reconciled.

The course changes and submodule pins are staged, with no course commit or pushes. Review git status and both diffs before continuing. The original working tree already had backlog/TODO.md modified and the TASK-275 record untracked. Use the backlog CLI for any further task edits. Submodule commits are local on main. The course validator requires a clean labs checkout at the staged gitlink. Do not reset or reinitialize those submodules. Publish only with authorization, with the three submodules available before publishing the course pins.

Implementation is in design/contracts.ncl, the exercise, draft, session, quiz and competency contracts, design/helpers/plans.py, the knowledge index and lecture 07 build. The explicit nested records matter for NLS. Dotted operation definitions lost hover documentation in the lab probe. Literal whole-record contracts also exposed documentation for lectures and quizzes. The tool renderer now links to the activity when a nested operation reuses its name. Regenerated design/curriculum/tools.md for line anchors and design/plans/review.md for input hashes.

Verified 100/100 before and after exports with only the intentional indicators-order rename. Also compared the raw lecture 07 build, checked NLS hover and definition, ran nix fmt -- labs, validated weekly plans, all 15 design renderer drift checks, all 10 lab README checks and the public fixture, quiz drift and wiki/build.py --check. No errors in /tmp/t275regenlog. The temporary comparison scripts and data are /tmp/t275snap.py, /tmp/t275before, /tmp/t275polished and /tmp/t275nls.py. No private snapshots belong in the course repo. Focused tests in /tmp/t275new passed 94 tests and 18 subtests. /tmp/t275retry and /tmp/t275rerun also passed.

Next session should first inspect /tmp/t275tests (full pytest started before final edits, PID 3340182) and /tmp/t275finalsuite (fresh labs, competency records, quiz, exercise and tool tests, PID 3353394). Both were running at handoff and may stop when the session ends. The earlier run loaded outdated tests and began with dirty lab sources. Several failures already pass in focused reruns. Run uv run pytest from the course root on the final files to obtain a definitive result, resolve any remaining failures, and check git diff --cached --check. If temporary logs are gone, rerun checks per design/AGENTS.md. Review all six acceptance criteria, update the task summary and DoD through Backlog, and mark Done only after verification. No outstanding user decision is needed for local validation.

Resumed after handoff. The two partial logs lacked final results. A fresh uv run pytest on the staged revisions passed all 455 tests in 499.06 seconds with no skips. Rechecked 100 saved exports, NLS action hover and definition at line 69, order placement across 172 explicit collections, and git diff --cached --check. Updated the worked checkpoint example to use a nested checks record and verified it with the exercise contract after supplying omitted fields.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated activities, operations, checks and indicators to named records with matching plural order fields. Closed contracts derive identities and validate members and order while keeping definitions available to NLS. Export helpers preserve ordered arrays for consumers. All 455 tests passed, 100 exports matched apart from the indicators-order rename, and generated views passed drift checks. The three private commits remain local and must be available before publishing the staged course pins.
<!-- SECTION:FINAL_SUMMARY:END -->
