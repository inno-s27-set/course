---
id: TASK-293
title: Declare wiki tools on every competency level
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T22:28:02Z'
updated_date: '2026-12-30T07:56:54Z'
labels:
  - design
  - curriculum
dependencies: []
references:
  - design/competencies/competency.ncl
  - design/competencies/cmp
  - wiki/registry.ncl
  - design/contracts.ncl
  - design/helpers/render/render_competency_records.py
  - design/helpers/plans.py
  - TASK-292
documentation:
  - doc-23
  - doc-10
modified_files:
  - design/catalog-contracts.ncl
  - design/competencies/cmp/communicate-evidence.md
  - design/competencies/cmp/communicate-evidence.ncl
  - design/competencies/cmp/determine-requirement.md
  - design/competencies/cmp/determine-requirement.ncl
  - design/competencies/cmp/diagnose-discrepancy.md
  - design/competencies/cmp/diagnose-discrepancy.ncl
  - design/competencies/cmp/evaluate-check.md
  - design/competencies/cmp/evaluate-check.ncl
  - design/competencies/cmp/evaluate-repairs.md
  - design/competencies/cmp/evaluate-repairs.ncl
  - design/competencies/cmp/explain-transformation.md
  - design/competencies/cmp/explain-transformation.ncl
  - design/competencies/cmp/inspect-stored-state.md
  - design/competencies/cmp/inspect-stored-state.ncl
  - design/competencies/cmp/interpret-ci-run.md
  - design/competencies/cmp/interpret-ci-run.ncl
  - design/competencies/cmp/judge-compliance.md
  - design/competencies/cmp/judge-compliance.ncl
  - design/competencies/cmp/localize-reachability-failure.md
  - design/competencies/cmp/localize-reachability-failure.ncl
  - design/competencies/cmp/locate-code.md
  - design/competencies/cmp/locate-code.ncl
  - design/competencies/cmp/prepare-change.md
  - design/competencies/cmp/prepare-change.ncl
  - design/competencies/cmp/prevent-credential-disclosure.md
  - design/competencies/cmp/prevent-credential-disclosure.ncl
  - design/competencies/cmp/reconcile-metric.md
  - design/competencies/cmp/reconcile-metric.ncl
  - design/competencies/cmp/recover-service.md
  - design/competencies/cmp/recover-service.ncl
  - design/competencies/cmp/reproduce-discrepancy.md
  - design/competencies/cmp/reproduce-discrepancy.ncl
  - design/competencies/cmp/run-known-revision.md
  - design/competencies/cmp/run-known-revision.ncl
  - design/competencies/cmp/trace-behavior.md
  - design/competencies/cmp/trace-behavior.ncl
  - design/competencies/cmp/verify-access-rule.md
  - design/competencies/cmp/verify-access-rule.ncl
  - design/competencies/cmp/verify-deployment.md
  - design/competencies/cmp/verify-deployment.ncl
  - design/competencies/competency.ncl
  - design/contracts.ncl
  - design/coverage.md
  - design/curriculum/tool-indicators.md
  - design/curriculum/tools.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render/render_competency_records.py
  - design/helpers/render/render_tools.py
  - design/helpers/tests/plans/support.py
  - design/helpers/tests/test_assumption_records.py
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_competency_records.py
  - design/helpers/tests/test_constraint_records.py
  - design/helpers/tests/test_course_coverage.py
  - design/helpers/tests/test_decision_records.py
  - design/helpers/tests/test_exercises.py
  - design/helpers/tests/test_pain_point_records.py
  - design/helpers/tests/test_registry.py
  - design/helpers/tests/test_risk_records.py
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/tests/test_tos_records.py
  - design/helpers/tests/test_weekly_evidence.py
  - design/operations.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/review.md
  - design/revision.md
ordinal: 170000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The current catalogue stores tool IDs on a few indicators and applies the same classification to every level. Authors need each performance to specify the interfaces it actually uses, including an explicit empty list for reasoning over supplied material. See doc-23 for the agreed model after TASK-292.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every Basic, Intermediate and Advanced record explicitly declares tools. All listed tools apply together. An empty list denotes a tool-free performance. No defaults, inherited tools, alternatives or required/optional categories are used.
- [x] #2 Authors use direct wiki locators such as topics.devshell.tools.nix and topics."containers/storage".tools.docker-compose. Validation rejects missing lists, raw IDs, duplicate tools, non-tools and tools outside the course. Exports retain canonical IDs and the registry can be rebuilt from the wiki.
- [x] #3 Catalogue wording and evidence justify each tool list. Review all seven former intrinsic or examples declarations, including change-container, without assuming that all examples are needed together. Distinguish different procedures where the evidence warrants it.
- [x] #4 Generated competency records expose each level’s tools. Tests cover different lists across levels, multiple tools, explicit empty lists and invalid references. Existing operation sources remain readable during migration and the impact on current reports is recorded.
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
1. Validate direct wiki records and export distinct course tool IDs on each level per doc-23.
2. Review performances and evidence, migrate the catalogue, and render per-level tools.
3. Keep existing operation data readable, test validation and report behavior, regenerate and compare reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Migrated 219 levels across 73 indicators. The shared catalogue contracts now load before either generated course registry file exists. Direct wiki records resolve to IDs before duplicate and membership checks. Reviewed the seven former declarations and the remaining catalogue. Activation combines shell and Nix, runtime verification uses Python plus shell lookup at Basic, capture uses the shell, and patch handling uses Git. Compose changes container lifecycles. Live mount inspection combines Compose service identity with Docker mount data. Joins and comparisons judge supplied rows without assigning either query client. Basic revision comparison likewise needs no Git operation. Higher checkout inspection and staging use Git.

Compared generated reports with the original tree. Two Week 1 shell uses move from incidental to practice and four Week 3 live mount operations add Docker alongside Compose. Demand paths increase from 350 to 356, unknown from 345 to 351, with 5 OK unchanged. No client credit comes from the join or comparison levels. Existing Week 7 client bindings still appear as legacy evidence until TASK-294 and TASK-297. Review wrapper-assisted collection in Week 3 under TASK-294. No scheduling, assessment policy or private operation edits.

Verified the clean registry rebuild, invalid references and catalogue exports. Compared all 219 exported levels with the generated pages (196 empty, 16 single-tool, 7 two-tool). All 488 pytest cases passed across grouped runs and reruns. Updated three old report expectations after verifying the four new guided Docker readings. The wiki check, plan validation, all design renderers and drift checks, all ten lab README checks and the Lab 7 fixture, and git diff --check passed. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
All 219 performances explicitly declare wiki tools. The registry rebuilds without a generated course index and exports canonical IDs. Generated records and reports reflect the six additional practice demands. All 488 tests passed across grouped runs. Legacy operation bindings remain readable for the planned migration in TASK-294 through TASK-297.
<!-- SECTION:FINAL_SUMMARY:END -->
