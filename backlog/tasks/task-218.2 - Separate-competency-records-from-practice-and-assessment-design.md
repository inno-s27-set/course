---
id: TASK-218.2
title: Separate competency records from practice and assessment design
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T11:33:42Z'
updated_date: '2026-12-26T11:39:25Z'
labels:
  - curriculum
dependencies: []
references:
  - design/competencies/competency.ncl
documentation:
  - doc-10
modified_files:
  - design/README.md
  - design/assessment/assessment.md
  - design/competencies/README.md
  - design/competencies/cmp/communicate_evidence.md
  - design/competencies/cmp/communicate_evidence.ncl
  - design/competencies/cmp/determine_requirement.md
  - design/competencies/cmp/determine_requirement.ncl
  - design/competencies/cmp/diagnose_discrepancy.md
  - design/competencies/cmp/diagnose_discrepancy.ncl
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
  - design/constraints/con/feasibility_without_ai.md
  - design/constraints/con/feasibility_without_ai.ncl
  - design/curriculum/competencies.html
  - design/delivery/independent-work.md
  - design/helpers/README.md
  - design/helpers/render/render_competencies.py
  - design/helpers/render/render_competency_records.py
  - design/helpers/tests/test_competencies.py
  - design/helpers/tests/test_competency_records.py
  - design/model.md
  - design/plans/review.md
  - design/assessment/competency-evidence.md
  - design/curriculum/competency-practice.md
parent_task_id: TASK-218
ordinal: 144000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The diagnosis pilot repeats assessment guidance and treats related skills as prerequisites. Simplify the catalog before expanding the indicators.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All CMP records omit lab, exam, support, dependency and evidence note fields. Rationale follows description or legacy performance.
- [x] #2 Practice and assessment documents preserve the examples, pilot coverage, proposed minimums, support rules and evidence limits.
- [x] #3 Authoring guidance, generated views and tests reflect the separation and retain per-level performance and evidence.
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
1. Move examples to curriculum, exam evidence to assessment and support to delivery, preserving CMP links.
2. Simplify all CMP sources, contract, index, renderer, guidance and tests.
3. Regenerate outputs, verify moved content and run drift checks and pytest.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Removed the five fields from all 20 records and both generated views. Exercise authors own actual prerequisites. Practice examples, support and pilot evidence now live in separate Markdown guides linked by CMP. The migration comparison verified every retained field, example, support condition, coverage group, minimum and interpretation limit against the original exports and checked guide links. The full suite exposed a dependency column in the HTML review, which was removed. DOC-10 and TASK-220 criterion 2 still refer to preserving dependencies. Automatic approval review declined the combined follow-up edit, so these remain for reconciliation.

All design renderers and drift checks, wiki, plans, lab README checks and git diff --check passed. Full pytest passed 209 tests and 172 subtests. No checks skipped. Readiness hashes refreshed for weeks 3, 4 and 7.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Simplified all 20 CMP records and moved practice, assessment and support guidance to linked documents. All checks passed. Pilot rules and proficiency descriptors are unchanged. DOC-10 and TASK-220 still mention dependencies as noted above.
<!-- SECTION:FINAL_SUMMARY:END -->
