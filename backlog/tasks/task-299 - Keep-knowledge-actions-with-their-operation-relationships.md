---
id: TASK-299
title: Keep knowledge actions with their operation relationships
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T09:56:10Z'
updated_date: '2026-12-30T10:47:23Z'
labels:
  - design
  - curriculum
dependencies: []
references:
  - design/contracts.ncl
  - design/curriculum/knowledge-index.ncl
  - design/helpers/plans.py
  - design/helpers/course_coverage.py
  - design/helpers/render/progression.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_knowledge.py
documentation:
  - doc-24
modified_files:
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/knowledge-index.ncl
  - design/curriculum/progression.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/relationship-actions.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_quizzes.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/weekly_intent.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_weekly_intent.py
  - design/model.md
  - design/operations.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/review.md
ordinal: 176000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
An operation currently names each concept or principle in a relationship and describes its actions in a separate list keyed only by item. That loses the distinction between recalling a rule as a prerequisite and practising its application in the same step. Authors and both evidence collectors need to preserve that distinction while the pinned teaching and quiz sources migrate.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel and Python support doc-24 for staff and student operations, checkpoints and quizzes. Introductions take a knowledge list. Requires, practises and assesses group registered concepts and principles under recognize, recall, explain or apply alongside exact levels.
- [x] #2 Tests accept multiple actions on one item, including required recall with practised or assessed application. They reject duplicate canonical pairs within or across relationships, invalid action names, invalid references, repeated exact levels and conflicting old and new declarations.
- [x] #3 The Nickel index and Python reviews agree on the actions for each operation, relationship and item. A prerequisite earns no practice or check credit, exposure earns no student action, and one check with multiple actions or solution steps counts once.
- [x] #4 Existing pinned sources remain readable during migration. Tests cover equivalent old and new examples, actor restrictions, supporting steps, private quiz review gaps, guidance, timing, changed cases and level-derived tools. No unclassified use gains an inferred action.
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
1. Extend the operation contracts to accept doc-24 relationships, validate resolved item/action pairs and exact levels, and keep the pinned legacy operations readable without mixing syntaxes.
2. Read each relationship separately in the Nickel index and Python helpers, including prerequisites, weekly practice, check rollups and level-derived tools. Keep exposure and unclassified uses separate from exact performance.
3. Test both syntaxes and rejection cases through lecture, lab, checkpoint and private quiz contexts. Update authoring guidance, regenerate the reviews and compare scheduled evidence with the pinned baseline.
4. Run the design validation suite, record evidence and leave source migrations to TASK-300 through TASK-303.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
## Session handoff · 2026-12-30, 10:32 UTC

TASK-299 remains In Progress at the user’s request for a handoff. The work is in the shared checkout on main at e718b9e. No commit was made. Review both `git diff --cached` and `git diff` on resume. The design changes are staged, including the new fixture and generated reviews. Check whether the latest Backlog notes still need staging. Leave the unrelated edit in backlog/TODO.md alone.

### Implementation

- Read doc-24 and design/AGENTS.md. The shared operation syntax is implemented. All pinned submodules, weekly target declarations and authored lecture, lab and quiz sources are unchanged. TASK-300 through TASK-303 own migration and eventual removal of compatibility.
- design/contracts.ncl resolves grouped knowledge references and exact levels before comparing item/action pairs. Introductions carry lists without actions. Legacy and level-only groups keep their flat ID export so the pinned schedule remains readable. Plain legacy references stay unique by item, including an annotated prerequisite repeated as an introduction. Mixing old and new knowledge in one operation is rejected.
- design/curriculum/knowledge-index.ncl and design/helpers/plans.py collect actions per relationship. Python relationship_targets returns tuples by item and operation_learning yields (ref, role, actions). Operation events now inherit lecture support consistently. Prerequisites and exposure earn no practice or check credit. Unknown actions stay unresolved even when quiz sampling has a performance. Checks retain source operations and count once per target. The grouped private answer key distinguishes required and assessed actions, and quiz review gaps still expose only their prerequisite links in public reviews.
- Added automated coverage for design/helpers/fixtures/relationship-actions.ncl, invalid and equivalent declarations, exact levels and tools, actors, supporting steps, timing, guidance, changed cases, check rollups, quiz gaps and privacy. Updated design/operations.md, design/helpers/README.md and design/model.md. Formatted the edited Nickel and Markdown inputs, regenerated all 15 design views and inspected the exposure, preparation and support changes.

### Verified

- Compared every scheduled event with the local pre-change snapshot at /tmp/task299-events-before.json. Keep it private and out of Git. To reproduce, use the pinned submodules at e718b9e (only Backlog changed since fb1299e) and serialize [vars(e) for p in load_plans().values() for e in scheduled_events(p)] as JSON. All 405 events have identical sources, relationships, actions, levels and timing. The only differences are inherited lecture support on 10 level introductions and one level practice. This matches Nickel.
- No action was inferred for five broad teaching links or for the loopback practice in explain-destinations and the composite-key prerequisites in join-accounts and group-filtered-choices. The only change in design/plans/review.md is the Week 2 input hash. Reproduced both hashes using labs 7286747 and ccddd50. Four comments were removed in the earlier Lab 02 pin update.
- The focused operation relationships, knowledge, weekly intent and progression run passed 126 tests and 386 subtests. The three subsequently added invalid quiz-gap cases passed separately. The wiki check, validation of all 11 plans, staged and unstaged whitespace checks passed. Scanned 282 private fields from 45 questions against 166 design Markdown and HTML pages outside fixtures. No verbatim matches.
- All 15 design renderer drift checks passed, plus render_quizzes.py --check and render_lab_readmes.py --check for labs/lab-01 through lab-10 and design/helpers/fixtures/lab-07. Both Git whitespace checks passed after regeneration.

### Resume here

1. The remaining validation is the full `uv run pytest -q` run. It was still in progress at 10:32 UTC (pytest PID 948486) with no failures shown and no final result. Check whether it is still running before starting a second copy. If its output is unavailable, rerun from the repository root and record the result. The focused tests above are complete.
2. Review the diff against HEAD, including generated views and the latest task notes, and rerun `git diff --check` and `git diff --cached --check`. Keep the task’s generated outputs together with the inputs. No outstanding product decision is known.
3. Read `backlog agent-instructions` and the task-finalization guide before checking acceptance criteria or Definition of Done, writing the final summary or marking Done. None of these have been claimed yet.

Completed the handoff. The full suite exposed two missing-competency diagnostics hidden by the generic operation check. Restored catalogue validation before that check so authors see the offending reference. The focused rerun passed 99 tests and 28 subtests. The final uv run pytest -q passed 534 tests and 719 subtests. Reviewed the staged changes and generated outputs. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Nickel and Python now retain knowledge actions separately for requirements, practice and assessment. Introductions record exposure and each check counts once per target while retaining its solution steps. Updated authoring guidance and generated reviews. Full tests, plan validation, renderer drift checks and pinned evidence comparison passed. Legacy declarations remain supported until TASK-300 through TASK-303 complete migration and cleanup.
<!-- SECTION:FINAL_SUMMARY:END -->
