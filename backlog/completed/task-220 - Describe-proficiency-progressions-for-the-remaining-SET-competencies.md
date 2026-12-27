---
id: TASK-220
title: Describe proficiency progressions for the remaining SET competencies
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T10:47:51Z'
updated_date: '2026-12-26T12:31:49Z'
labels:
  - curriculum
dependencies:
  - TASK-218
references:
  - design/competencies/cmp
documentation:
  - doc-10
modified_files:
  - design/README.md
  - design/competencies/README.md
  - design/competencies/cmp/communicate_evidence.md
  - design/competencies/cmp/communicate_evidence.ncl
  - design/competencies/cmp/determine_requirement.md
  - design/competencies/cmp/determine_requirement.ncl
  - design/competencies/cmp/evaluate_check.md
  - design/competencies/cmp/evaluate_check.ncl
  - design/competencies/cmp/evaluate_repairs.md
  - design/competencies/cmp/evaluate_repairs.ncl
  - design/competencies/cmp/explain_transformation.md
  - design/competencies/cmp/explain_transformation.ncl
  - design/competencies/cmp/inspect_stored_state.md
  - design/competencies/cmp/inspect_stored_state.ncl
  - design/competencies/cmp/interpret_ci_run.md
  - design/competencies/cmp/interpret_ci_run.ncl
  - design/competencies/cmp/judge_compliance.md
  - design/competencies/cmp/judge_compliance.ncl
  - design/competencies/cmp/localize_reachability_failure.md
  - design/competencies/cmp/localize_reachability_failure.ncl
  - design/competencies/cmp/locate_code.md
  - design/competencies/cmp/locate_code.ncl
  - design/competencies/cmp/prepare_change.md
  - design/competencies/cmp/prepare_change.ncl
  - design/competencies/cmp/prevent_credential_disclosure.md
  - design/competencies/cmp/prevent_credential_disclosure.ncl
  - design/competencies/cmp/reconcile_metric.md
  - design/competencies/cmp/reconcile_metric.ncl
  - design/competencies/cmp/recover_service.md
  - design/competencies/cmp/recover_service.ncl
  - design/competencies/cmp/reproduce_discrepancy.md
  - design/competencies/cmp/reproduce_discrepancy.ncl
  - design/competencies/cmp/run_known_revision.md
  - design/competencies/cmp/run_known_revision.ncl
  - design/competencies/cmp/trace_behavior.md
  - design/competencies/cmp/trace_behavior.ncl
  - design/competencies/cmp/verify_access_rule.md
  - design/competencies/cmp/verify_access_rule.ncl
  - design/competencies/cmp/verify_deployment.md
  - design/competencies/cmp/verify_deployment.ncl
  - design/competencies/competency.ncl
  - design/curriculum/expectations.md
  - design/helpers/README.md
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_competency_records.py
  - design/helpers/tests/test_competency_records.py
  - design/plans/review.md
  - design/competencies/evidence-review.md
ordinal: 141000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The diagnosis pilot covers one investigation skill. Instructors need equivalent descriptions across the catalog to identify which student decisions require more practice.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every remaining active CMP has distinct observable indicators with Basic, Intermediate and Advanced descriptors that vary support, complexity or judgment while retaining the action.
- [x] #2 Review each existing evidence item against the indicators and document omissions or overlaps. Preserve IDs, dependencies, support limits and exam coverage.
- [x] #3 Generated pages cover the catalog and validation detects competencies missing indicators after migration.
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
1. Map each former evidence bullet to a distinct decision and write three levels with inspectable evidence. Leave new SET judgments pending for separate review.
2. Document coverage and overlaps, require indicators in Nickel and remove legacy rendering paths.
3. Regenerate the catalog and reviews, verify preserved metadata and run drift checks and tests.

4. Review performance against evidence at each level, close gaps in observable results, and test duplicate actions and repeated descriptors before regenerating and validating the catalog.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Mapped all 60 former evidence bullets in order to 60 indicators across 19 records. design/competencies/evidence-review.md explains overlapping observations and the decisions they support. Compared source prefixes and evidence counts against HEAD and verified all mapped keys. Kept diagnosis unchanged and left new expectations pending for TASK-221 so descriptors do not set policy. Removed the temporary dual format and require indicators during Nickel validation. Focused tests passed (14 tests and 44 subtests).

All design renderers and drift checks, wiki and plan validation, lab README checks, 432 local link targets and git diff --check passed. Full pytest passed with 211 tests and 180 subtests. No required checks skipped. Weekly readiness changes are input revisions only.

Review found that some descriptors allowed a plan or invocation in place of observed results. Revised seven competencies to align performance and evidence, including smoke tests, patch replays and paired access attempts. Added checks for duplicate action labels, identical performance text across levels and missing or duplicate overview rows. Exact text checks still require human review for meaning. Verified all 60 mappings and preserved metadata against bab890b. Wiki, 11 plans, all design renderers and drift checks, lab README checks, git diff --check and pytest (211 tests, 182 subtests) passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added 60 three-level indicators with inspectable evidence across the remaining 19 CMPs. Documented overlaps and verified complete coverage against the previous records. All 20 pages and the overview now require indicators. Full tests and drift checks passed. TASK-221 retains the practice and assessment review for pending expectations.

Review tightened evidence in seven competencies and added regression checks for distinct progressions and overview coverage. The full suite and generated-file checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
