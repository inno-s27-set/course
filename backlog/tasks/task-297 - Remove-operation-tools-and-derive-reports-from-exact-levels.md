---
id: TASK-297
title: Remove operation tools and derive reports from exact levels
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T22:28:47Z'
updated_date: '2026-12-30T09:11:03Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-295
  - TASK-296
references:
  - design/contracts.ncl
  - design/competencies/competency.ncl
  - design/helpers/plans.py
  - design/helpers/render/render_tools.py
  - design/helpers/course_coverage.py
  - design/operations.md
  - design/helpers/README.md
  - design/README.md
documentation:
  - doc-23
modified_files:
  - design/README.md
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/progression.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/course_coverage.py
  - design/helpers/fixtures/knowledge-demands.ncl
  - design/helpers/fixtures/operation-checks.ncl
  - design/helpers/fixtures/operation-levels.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/progression.py
  - design/helpers/render/render_coverage.py
  - design/helpers/render/render_readiness.py
  - design/helpers/render/render_scope.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_knowledge.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_checks.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_operation_levels.py
  - design/helpers/tests/test_operation_relationships.py
  - design/helpers/tests/test_prerequisites.py
  - design/helpers/tests/test_progression.py
  - design/helpers/tests/test_quiz_questions.py
  - design/helpers/tests/test_readiness.py
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/tests/test_tools.py
  - design/helpers/tests/test_weekly_intent.py
  - design/operations.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
ordinal: 174000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once all teaching and assessment sources express the actual performances, keeping legacy selections or broad competency references would let authors reintroduce conflicting claims. Make the exact level the single source of tool information for operations and make differences from the previous reports reviewable.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Nickel and Python reject operation tools, even when empty, bare indicators and whole competency references in requires, introduces, practises and assesses. Preserve concepts, principles, valid empty relationships, actor rules and high-level planning references.
- [x] #2 No indicator intrinsic or examples fields, local tool bindings, alternative selection logic or migration fallbacks remain. Reports derive each operation’s tools solely from the referenced levels, retaining actor, relationship, exact level, timing, source, scope and assistance where known.
- [x] #3 Tests distinguish a reviewed empty list from unknown coverage, a multi-tool performance from alternatives, and a Basic prerequisite from Intermediate practice of the same tool. Summaries deduplicate without losing evidence or counting activity time or checks twice.
- [x] #4 Compare the migrated schedule against the TASK-292 baseline at 9e303c3. Account for added and lost claims by operation and relationship, including conditional work and setup. Verify that provisioning alone gives no credit and private evidence stays private.
- [x] #5 Author guides and examples agree with the enforced contracts. All plans, affected generated pages, tool and coverage reports, drift checks and relevant test suites pass with the pinned labs, lectures and assessment materials.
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
1. Reconstruct the pinned TASK-292 schedule and compare public claims by operation, actor, relationship and level. Review setup and private boundaries.
2. Close Nickel and Python operation contracts and simplify level-derived evidence, summaries and coverage. Update examples and tests.
3. Regenerate reviews and verify drift, plans, pinned materials and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared validated plans and design/curriculum/tools.md at 9e303c3 (labs 19dd848, lectures d794680, assessment a08246a) and the migrated pins (7286747, b844a22, 8151d81). All 127 public operations retain order, week, actor, parent minutes, role or check guidance, and concept and principle relationships. The new conditional docker-version shares the checkout activity budget. Counted each (operation, relationship, exact level, tool) once, including practice checks. Of 39 old claims, three remain identical, 36 disappear and 42 are added for 45 now. Requires 0 → 5, introduces 11 → 6, practises 27 → 32, assesses 1 → 2. The two current assessment claims belong to one practice check. Neither counts as individual sampling.

### Changes by operation

Each entry shows the indicator and tool keys at Basic unless marked Intermediate. The operation ID identifies the source week and scope. Introductions in this comparison are staff demonstrations. The other rows describe student work. An empty side means no change in that direction.

| Operation | Relationship | Removed | Added |
| --- | --- | --- | --- |
| OP@PLAN-01//ACT:fresh-checkout//verify-source | introduces | review-diff (git), identify-checkout (git) | — |
| OP@LAB-01//EX-01//ACT:checkout//checkout | practises | — | activate-shell (nix), activate-shell (terminal-and-shell), run-command (terminal-and-shell), verify-runtime (terminal-and-shell) |
| OP@LAB-01//EX-01//ACT:checkout//docker-version | requires | — | run-command (terminal-and-shell) |
| OP@LAB-01//EX-01//ACT:checkout//docker-version | practises | — | read-docker-version (docker) |
| OP@LAB-01//EX-01//ACT:recover//recover | practises | — | activate-shell (terminal-and-shell) |
| OP@LAB-01//EX-03//ACT:compare//compare | practises | review-diff (git) | — |
| OP@LAB-01//EX-01//CHECK:restart//show | assesses | — | verify-runtime (python-interpreter), verify-runtime (terminal-and-shell) |
| OP@PLAN-02//ACT:opening-incident//opening-incident | introduces | identify-checkout (git) | — |
| OP@PLAN-02//ACT:trace-link//trace-link | introduces | compare-trace (browser) | follow-links (browser) |
| OP@PLAN-02//ACT:prepare-change//prepare-change | introduces | match-run (github-actions), trace-approval (github) | — |
| OP@PLAN-02//ACT:verify-deployment//verify-deployment | introduces | match-build (browser), replay-endpoint (browser) | follow-links (browser) |
| OP@LAB-02//EX-01//ACT:baseline//baseline | requires | — | run-command (terminal-and-shell) |
| OP@LAB-02//EX-01//ACT:baseline//baseline | practises | — | follow-links (browser) |
| OP@LAB-02//EX-02//ACT:trace//trace | requires | — | run-command (terminal-and-shell) |
| OP@LAB-02//EX-02//ACT:trace//trace | practises | — | check-reversal (git), follow-links (browser) |
| OP@LAB-02//EX-03//ACT:review//review | requires | — | run-command (terminal-and-shell) |
| OP@LAB-02//EX-03//ACT:review//review | practises | match-run (github-actions), trace-approval (github) | read-actions (github-actions), review-pull-request (github), stage-edits (git) |
| OP@LAB-02//EX-04//ACT:staging//staging | requires | — | run-command (terminal-and-shell) |
| OP@LAB-02//EX-04//ACT:staging//staging | practises | match-build (browser), replay-endpoint (browser) | follow-links (browser) |
| OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup | practises | capture-baseline (docker-compose) | — |
| OP@LAB-03//EX-02//ACT:recover//record-baseline | practises | capture-baseline (docker-compose) | — |
| OP@LAB-03//EX-02//ACT:recover//restart-hung-app | practises | isolate-restart (docker-compose) | change-container (docker-compose) |
| OP@LAB-03//EX-02//ACT:recover//retry-and-verify | practises | verify-recovery (docker-compose) | — |
| OP@LAB-03//EX-03//ACT:compare//restart-postgresql | practises | change-container (docker-compose) | — |
| OP@LAB-03//EX-03//ACT:compare//replace-postgresql | practises | change-container (docker-compose) | — |
| OP@LAB-03//EX-03//ACT:compare//run-unavailable-control | practises | — | change-container (docker-compose) |
| OP@LAB-03//EX-03//ACT:compare//compare-mount | practises | inspect-mount (docker-compose) | inspect-mount (docker) |
| OP@LAB-03//EX-04//ACT:repair//recreate-postgresql | practises | change-container (docker-compose), inspect-mount (docker-compose) | inspect-mount (docker) |
| OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace | practises | change-container (docker-compose), inspect-mount (docker-compose) | inspect-mount (docker) |
| OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging | practises | change-container (docker-compose), inspect-mount (docker-compose) | inspect-mount (docker) |
| OP@LAB-03//EX-02//CHECK:recovery-demo//compare-services | assesses | verify-recovery (docker-compose) | — |
| OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout | practises | — | connect-host (ssh) |
| OP@LAB-04//EX-02//ACT:probe//request-loopback | practises | — | probe-curl (curl) |
| OP@LAB-04//EX-02//ACT:probe//match-control-event | practises | match-events (openobserve) | read-view (openobserve) |
| OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip | practises | — | probe-curl (curl), read-view (openobserve) |
| OP@LAB-04//EX-03//ACT:retest//match-events | practises | match-events (openobserve) | read-view (openobserve) |
| OP@PLAN-07//ACT:lookup//filter-choices | introduces | select-record (pgadmin) | query-pgadmin (pgadmin) |
| OP@PLAN-07//ACT:lookup//join-accounts | introduces | — | query-pgadmin (pgadmin) |
| OP@PLAN-07//ACT:lookup//rerun-after-switch | introduces | compare-rows (pgadmin) | query-pgadmin (pgadmin) |
| OP@PLAN-07//ACT:group//group-before-after | introduces | match-population (pgadmin) | query-pgadmin (pgadmin) |
| OP@LAB-07//EX-02//ACT:inspect//adapt-lookup | practises | compare-rows/intermediate (psql) | query-psql/intermediate (psql) |
| OP@LAB-07//EX-02//ACT:inspect//repeat-lookup | practises | compare-rows/intermediate (psql) | query-psql (psql) |
| OP@LAB-07//EX-02//ACT:join//join-accounts | practises | compare-rows (psql) | query-psql (psql) |
| OP@LAB-07//EX-03//ACT:compare//group-filtered-choices | practises | match-population (psql) | query-psql (psql) |

### Evidence and setup

- Week 1 keeps Python runtime verification at checkout, Nix activation in recover and shell capture in capture. The shell is also required for activation and runtime verification. Checkout and diff interpretation alone cannot establish Git use. The optional Docker probe moves from recover to checkout. A missing executable supplies only shell evidence. Reading Client and Server output depends on installation.
- Week 2 distinguishes navigation, staging, reverse preflight, protected review and reading Actions from reasoning over supplied revisions, approvals, CI records and deployments. Invoking supplied helpers requires shell command execution. Python runtime selection and SSH host verification are absent.
- Week 3 retains Compose control for the app restart and unavailable control. The helper performs the database changes. Four live mount inspections read Docker fields. Recovery and saved comparisons can use observations alone.
- Week 4 separates connection, curl probes and OpenObserve use from interpreting host, route and event evidence. A prepared tunnel or a refreshed viewer alone cannot establish forwarding. Equivalent methods remain eligible for checks.
- Week 7 separates pgAdmin demonstrations from psql execution and saved-row reasoning. Independent adaptation precedes guided practice. The five previously supplied or saved cases (mount-demo/inspect-mount, filter-demo/compare-choices, replay-demo/compare-inputs and compare-tallies, repeat-demo/compare-candidates) remain tool-free.
- Retired 199 definite inventory entries across 89 operations and one optional Docker entry. The 31 former local annotations remain inspectable at the baseline. Setup lives in delivery and exercise instructions. Removing environment-only mentions shifts first recorded GitHub to Week 2 and SSH and curl to Week 4. The lab script, VS Code, pnpm and uv no longer appear just because they enable a lab. Lecture summaries still describe exposure. TASK-294 and TASK-295 document the evidence limits and remaining gaps. TASK-296 covers the private comparison.

### Implementation and verification

Nickel and Python now accept only concepts, principles and exact levels on operations. Weekly intent, teaching links and quiz eligibility keep their own contracts. A claim carries one tool or a reviewed tool-free level. Operation and check summaries deduplicate tools while preserving individual evidence in coverage. Removed the transitional environment table and local choices because they allowed a second source of claims. Activity and check timing, assistance and scoped sampling remain with their owners.

Validated 11 plans, regenerated all 15 design reviews and ran drift checks, including a final tools.md regeneration and check. Wiki, ten labs, the Lab 7 fixture, private quiz pages and whitespace passed. All 495 collected tests passed across grouped runs and targeted reruns. Stopped the redundant full run after the activity suite passed. Updated stale fixtures that supplied whole competencies or depended on deleted inventory fields, and reran the affected tests. No required checks skipped. Compared the 45 quiz questions with public output by scanning 173 design Markdown and HTML pages for 166 distinct private strings. No matches.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Operations now derive tools exclusively from exact indicator levels. Removed local selections and the environment inventory, updated guides and generated reviews, and recorded the operation-by-operation comparison with 9e303c3. The 45 current claims include conditional practice and a practice-only check. All 495 tests and required drift checks passed across grouped runs and reruns. No private quiz prose was found in public pages. TASK-298 owns retiring the historical catalogue. TASK-192 and TASK-221 retain preparation and proficiency reviews.
<!-- SECTION:FINAL_SUMMARY:END -->
