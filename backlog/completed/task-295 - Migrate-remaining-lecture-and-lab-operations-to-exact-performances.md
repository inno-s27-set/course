---
id: TASK-295
title: Migrate remaining lecture and lab operations to exact performances
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T22:28:29Z'
updated_date: '2026-12-30T08:31:44Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-294
references:
  - lectures
  - labs
  - design/helpers/fixtures/lab-07
  - design/operations.md
  - design/curriculum/tools.md
  - TASK-192
  - TASK-221
documentation:
  - doc-23
modified_files:
  - design/competencies/cmp/interpret-ci-run.md
  - design/competencies/cmp/interpret-ci-run.ncl
  - design/competencies/cmp/localize-reachability-failure.md
  - design/competencies/cmp/localize-reachability-failure.ncl
  - design/competencies/cmp/prepare-change.md
  - design/competencies/cmp/prepare-change.ncl
  - design/competencies/cmp/run-known-revision.md
  - design/competencies/cmp/run-known-revision.ncl
  - design/competencies/cmp/trace-behavior.md
  - design/competencies/cmp/trace-behavior.ncl
  - design/competencies/cmp/verify-deployment.md
  - design/competencies/cmp/verify-deployment.ncl
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/expectations.md
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/render/render_tools.py
  - design/helpers/tests/plans/test_activities.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_operation_coverage.py
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/operations.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-11/README.md
  - design/plans/review.md
  - design/registry-ids.ncl
  - design/revision.md
  - labs/lab-02/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-02/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-02/lab/exercises/exercise-03/exercise.ncl
  - labs/lab-02/lab/exercises/exercise-04/exercise.ncl
  - labs/lab-04/lab/exercises/exercise-01/TA.md
  - labs/lab-04/lab/exercises/exercise-01/exercise.ncl
  - labs/lab-04/lab/exercises/exercise-02/TA.md
  - labs/lab-04/lab/exercises/exercise-02/exercise.ncl
  - labs/lab-04/lab/exercises/exercise-03/exercise.ncl
  - lectures/lecture-02/session.ncl
ordinal: 172000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Outside the three worked weeks, broad competency targets and local tool selections still hide what a student must do. The schedule needs enough detail to distinguish command execution, operating a particular interface, and interpreting supplied results without duplicating tool declarations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All remaining lecture and lab operations, including demonstrations, solution steps, sampled checks and maintained lab fixtures, omit tools and use only exact levels for competency references. Valid concept-only, principle-only and supporting actions remain possible.
- [x] #2 Each former whole competency, environment item, binding and local evidence annotation has a justified destination or a documented gap. Preserve help, scope, source and conditions. Genuine provisioning needs remain available in delivery or exercise material without a duplicate operation inventory.
- [x] #3 Where interfaces differ, the catalogue distinguishes the procedures and their evidence. Review the Lab 4 host, forwarding, checkout and route actions against the instructions. Do not assign a level based on a product name or a guided role alone.
- [x] #4 Validate affected plans, generated lab and TA pages and reports against the pinned materials. Compare changed claims by operation and relationship. Preserve activity order, time budgets, check sampling and grading. Pass preparation gaps to TASK-192 and evidence gaps to TASK-221.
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
1. Audit pinned Week 2 and 4 teaching, samples and lab fixture against instructions and catalogue.
2. Separate supported procedures from evidence, remove operation inventories and broad targets, and record gaps.
3. Regenerate pages and reviews, compare operation relationships and schedule invariants, run checks and hand off gaps.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared course 3468c46 and its tools.md with labs bb887ef → 7286747 and lectures 3b6fd75 → b844a22. All 128 operations across 11 plans retain IDs, order, results, roles, knowledge and concept/principle targets. The 35 legacy inventories are gone. Activity and check metadata, minutes, quiz questions and sampling policy are unchanged. Two TA guidance blocks add provisioning before the original help.

Lecture 2. Opening-incident introduces revision identity on a timeline. It does not establish directory or Git inspection. Trace-link and verify-deployment introduce browser navigation alongside interpretation. Prepare-change introduces approval and CI matching from projected records. No staged exclusion, GitHub navigation or Actions operation is required there. Comparing printed direct-push timelines practises the protection concept alone. Shell, Git, Python, remote deployment and projection are delivery concerns in the session and Lab 2 setup.

Lab 2. All four activities require the supplied shell command procedure. Invoking Python helpers does not establish runtime selection. Baseline practises browser navigation and compares the returned release with the requested parent, also sampled without a browser requirement. Trace practises Git reverse preflight against the parent, not a complete patch cycle, and revisits both links. Review practises Git staging with an excluded note, protected GitHub review and reading two Actions runs separately from reasoning over the records. Staging practises checkout comparison and browser replay. SSH access enables the exercise but no remote identity check is requested there. GitHub and CI records can be supplied. Samples allow equivalent evidence. The four former scope statements are in the actions, with the original README section locators next to the practice levels.

Lab 4. Connect-and-compare-checkout practises connecting to the assigned SSH host and comparing its checkout. The sample shows host identity but only assesses the checkout comparison as a complete level. Build-deploy-and-probe, probe-build and probe-before-redeploy compare an endpoint to a requested release without requiring CI. Redeploy-and-compare requires that comparison. Deployment, updating a checkout safely, live publication inspection and Caddy route inspection remain unspecified procedures. No Git, Compose or curl credit from environment alone. The supplied tunnel and viewer refresh do not establish forwarding. Request-loopback and predict-and-try-assigned-ip practise the supplied curl probe. The latter also compares probes and refreshes the prepared view. Match-control-event and match-events distinguish OpenObserve operation from correlation by time, path and status. Repeat-requests practises direct route verification. Verify-route and match-event sample route and correlation by equivalent methods. Explain-destinations and diagnose retain knowledge targets because neither elicits the full next-probe evidence. No change to viewer isolation, sampling or grades.

The maintained fixture practises a prepared psql query. Printed events, sketching and supporting steps need no local inventory. Plans without detailed operations remain incomplete. Private quizzes and the transitional contract stay with TASK-296 and TASK-297. Follow-up notes added to TASK-192 and TASK-221.

Validated all 11 plans, 15 renderer drift checks, wiki build, ten lab guides and fixture including TA pages, and staged whitespace. All 489 collected tests passed across groups and reruns. Stopped the redundant full run after 31 passes once separate groups covered the remaining modules. Fixed the exact-level regression test for plans without checks and reran its module. No required validation skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated the remaining lecture, lab, sample and fixture operations to exact levels. Added ten indicators and separated interface practice from equivalent evidence. Regenerated reviews and TA pages against local pins. All 489 tests and drift checks passed. TASK-192 and TASK-221 retain preparation and proficiency gaps. Private quiz migration and contract cleanup remain separate.
<!-- SECTION:FINAL_SUMMARY:END -->
