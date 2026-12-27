---
id: TASK-223
title: >-
  Derive redundant course entity IDs in Nickel while preserving evaluated
  identities
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T14:46:24Z'
updated_date: '2026-12-26T15:06:15Z'
labels: []
dependencies: []
references:
  - design/contracts.ncl
  - design/helpers/problems.py
  - labs/lab-07/lab/exercises/exercise-03/exercise.ncl
modified_files:
  - design/assumptions/asm/group-schedule.ncl
  - design/assumptions/asm/prior-tool-experience.ncl
  - design/assumptions/asm/undisclosed-help.ncl
  - design/assumptions/assumption.ncl
  - design/competencies/README.md
  - design/competencies/cmp/communicate-evidence.ncl
  - design/competencies/cmp/determine-requirement.ncl
  - design/competencies/cmp/diagnose-discrepancy.ncl
  - design/competencies/cmp/evaluate-check.ncl
  - design/competencies/cmp/evaluate-repairs.ncl
  - design/competencies/cmp/explain-transformation.ncl
  - design/competencies/cmp/inspect-stored-state.ncl
  - design/competencies/cmp/interpret-ci-run.ncl
  - design/competencies/cmp/judge-compliance.ncl
  - design/competencies/cmp/localize-reachability-failure.ncl
  - design/competencies/cmp/locate-code.ncl
  - design/competencies/cmp/prepare-change.ncl
  - design/competencies/cmp/prevent-credential-disclosure.ncl
  - design/competencies/cmp/reconcile-metric.ncl
  - design/competencies/cmp/recover-service.ncl
  - design/competencies/cmp/reproduce-discrepancy.ncl
  - design/competencies/cmp/run-known-revision.ncl
  - design/competencies/cmp/trace-behavior.ncl
  - design/competencies/cmp/verify-access-rule.ncl
  - design/competencies/cmp/verify-deployment.ncl
  - design/competencies/competency.ncl
  - design/constraints/con/ai-assistance.ncl
  - design/constraints/con/consistent-delivery.ncl
  - design/constraints/con/course-workload.ncl
  - design/constraints/con/defense-capacity.ncl
  - design/constraints/con/deployment-access.ncl
  - design/constraints/con/entry-skills.ncl
  - design/constraints/con/exam-timetable.ncl
  - design/constraints/con/feasibility-without-ai.ncl
  - design/constraints/con/group-staffing.ncl
  - design/constraints/con/individual-authorship.ncl
  - design/constraints/con/investigation-time.ncl
  - design/constraints/con/official-gradebook.ncl
  - design/constraints/con/personal-laptops.ncl
  - design/constraints/con/practice-forks.ncl
  - design/constraints/con/staging-vm-resources.ncl
  - design/constraints/con/supervision-limits.ncl
  - design/constraints/con/swp-roles.ncl
  - design/constraints/con/system-complexity.ncl
  - design/constraints/con/tool-learning-time.ncl
  - design/constraints/constraint.ncl
  - design/contracts.ncl
  - design/course-decisions/cdr/allocate-lab-time.ncl
  - design/course-decisions/cdr/deploy-from-source.ncl
  - design/course-decisions/cdr/evaluate-lecture-polls.ncl
  - design/course-decisions/cdr/evaluate-supplied-repairs.ncl
  - design/course-decisions/cdr/independent-lab-histories.ncl
  - design/course-decisions/cdr/live-defense.ncl
  - design/course-decisions/cdr/private-labs-repository.ncl
  - design/course-decisions/cdr/private-lectures-repository.ncl
  - design/course-decisions/cdr/release-changes-together.ncl
  - design/course-decisions/cdr/staff-prepared-incident.ncl
  - design/course-decisions/cdr/supervised-investigation.ncl
  - design/course-decisions/decision.ncl
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/exercise.ncl
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl
  - design/helpers/labs.py
  - design/helpers/plans.py
  - design/helpers/render/render_lab_readmes.py
  - design/helpers/tests/exercise_sources.py
  - design/helpers/tests/plans/test_lectures.py
  - design/helpers/tests/test_assumption_records.py
  - design/helpers/tests/test_competency_records.py
  - design/helpers/tests/test_constraint_records.py
  - design/helpers/tests/test_decision_records.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_labs.py
  - design/helpers/tests/test_pain_point_records.py
  - design/helpers/tests/test_problems.py
  - design/helpers/tests/test_registry.py
  - design/helpers/tests/test_risk_records.py
  - design/helpers/tests/test_tos_records.py
  - design/labs/README.md
  - design/labs/draft.ncl
  - design/labs/exercise.ncl
  - design/labs/lab.ncl
  - design/pain-points/pain-point.ncl
  - design/pain-points/pp/debugging-information.ncl
  - design/pain-points/pp/imprecise-questions.ncl
  - design/pain-points/pp/limited-test-variants.ncl
  - design/pain-points/pp/missing-architecture-examples.ncl
  - design/pain-points/pp/missing-quality-test-examples.ncl
  - design/pain-points/pp/nested-instructions.ncl
  - design/pain-points/pp/node-requires-nix.ncl
  - design/pain-points/pp/overlooked-configuration.ncl
  - design/pain-points/pp/setup-delays.ncl
  - design/pain-points/pp/slow-marking.ncl
  - design/pain-points/pp/system-understanding.ncl
  - design/pain-points/pp/tool-recall.ncl
  - design/pain-points/pp/uncovered-questions.ncl
  - design/pain-points/pp/unequal-participation.ncl
  - design/pain-points/pp/ungrouped-poe-commands.ncl
  - design/pain-points/pp/wsl-performance.ncl
  - design/plans/review.md
  - design/risks/README.md
  - design/risks/risk.ncl
  - design/risks/risk/agent-file-access.ncl
  - design/risks/risk/ai-dependency.ncl
  - design/risks/risk/behavior-tracing.ncl
  - design/risks/risk/command-following.ncl
  - design/risks/risk/concurrent-downloads.ncl
  - design/risks/risk/defense-capacity.ncl
  - design/risks/risk/distorted-quiz-marks.ncl
  - design/risks/risk/evidence-policy-conflict.ncl
  - design/risks/risk/incomplete-grade-records.ncl
  - design/risks/risk/inconsistent-prompting.ncl
  - design/risks/risk/incorrect-starting-state.ncl
  - design/risks/risk/investigation-timeout.ncl
  - design/risks/risk/laptop-differences.ncl
  - design/risks/risk/lost-submission.ncl
  - design/risks/risk/marking-delay.ncl
  - design/risks/risk/quiz-exposure.ncl
  - design/risks/risk/revealing-repairs.ncl
  - design/risks/risk/staging-build-failure.ncl
  - design/risks/risk/ta-queues.ncl
  - design/risks/risk/unequal-practice.ncl
  - design/threshold-of-success/README.md
  - design/threshold-of-success/tos.ncl
  - design/threshold-of-success/tos/cohort-attainment.ncl
  - design/threshold-of-success/tos/supported-passes.ncl
  - labs
  - lectures
  - wiki/CONTRIBUTING.md
  - wiki/access.ncl
  - wiki/architecture.ncl
  - wiki/backend.ncl
  - wiki/browser.ncl
  - wiki/containers/storage.ncl
  - wiki/contracts.ncl
  - wiki/database.ncl
  - wiki/devshell.ncl
  - wiki/evidence.ncl
  - wiki/experiments.ncl
  - wiki/infrastructure.ncl
  - wiki/integration.ncl
  - wiki/investigation.ncl
  - wiki/networking.ncl
  - wiki/observability.ncl
  - wiki/patches.ncl
  - wiki/python.ncl
  - wiki/repairs.ncl
  - wiki/requirements.ncl
  - wiki/shell.ncl
  - wiki/ssh.ncl
  - wiki/test_build.py
  - wiki/testing.ncl
ordinal: 146000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors repeat ancestry and local keys in explicit IDs. Moving an activity or copying an exercise can leave stale references in its descendants. Cover currently authored Nickel entity IDs across the course, including inline definitions, wherever existing context determines the ID. Keep independent identities such as lab.id explicit when they are the sole source of identity. Consumers and standalone validation depend on the current evaluated values.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Account for every currently authored entity ID pattern, including labs, lectures, plans, assessment, design and wiki records. Document which IDs remain explicit and why.
- [x] #2 Nickel derives redundant IDs from existing parent context and local keys. Migrate affected definitions and fixtures without adding IDs to entities that lack them.
- [x] #3 Exercise record keys supply exercise.key. Ordered activities and operations retain their authored local keys and order. Reordering entries preserves their identities.
- [x] #4 Evaluated .id and existing .key values, references and rendered output remain compatible, including LAB-07, EX@LAB-07//EX-03 and OP@LAB-07//EX-03//ACT:predict//predict-stored-choice.
- [x] #5 Tests cover nested ID derivation, duplicate local keys in the same scope, reuse across parents and independent lab and exercise validation including problem discovery.
- [x] #6 Authoring documentation and examples show where to declare each identity once. Relevant validation and generated-output checks pass.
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
1. Snapshot evaluated lab, session, design and wiki records and classify authored IDs.
2. Derive catalogue IDs from keys, wiki terms from topic fields, and scheduled exercises and nested steps from their owning scope. Preserve standalone validation and local-only identities.
3. Migrate sources, fixtures and guides, exercise failure cases, compare exports and run drift checks and tests.

4. Review schedule identity boundaries, test stale and swapped inputs, correct derivation and validation, and rerun course checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated 91 catalogue records, 81 wiki terms, 38 lab exercises plus two public fixtures and the keyed steps in labs and lectures. Standalone exercise contracts validate local keys before the schedule supplies ancestry. Independent local IDs and outcome numbers stay explicit. Lab and lecture commits c9136e3 and d79cce0 are local and their pins are staged so the course validator can verify the sources.

Compared 134 sorted JSON exports byte for byte before and after migration. Course-wide problem discovery found 10 records. All 11 plans, the wiki, 15 renderer drift checks, ten lab README checks and the public fixture passed. Pytest passed 216 tests and 197 subtests. After removing remaining IDs in synthetic exercise fixtures, the affected suites passed 26 tests and 50 subtests. Formatting and git diff --check passed. No validation was skipped.

Review reproduced four failures before fixing them. Always merge the scheduled exercise identity so an authored ID cannot bypass derivation. Validate qualified operation IDs against the owning activity in labs, standalone lectures and weekly plans. Compare scheduled student instructions with the standalone destination source before writing any README. This adds an evaluation per exercise and preserves local-only step IDs. All 219 tests and 198 subtests passed, plus 11 plans, 10 discovered problems, wiki checks, 17 renderer checks, 10 lab README checks and the public fixture. Nickel formatting and diff checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Nickel derives catalogue, wiki term and scheduled exercise and step IDs from stable keys. The review fixed explicit exercise IDs bypassing derivation, stale operation ancestry and swapped student instructions. Existing outputs passed drift checks and the full test suite passed. The labs and lectures commits remain local and need publication before distributing the course pins.
<!-- SECTION:FINAL_SUMMARY:END -->
