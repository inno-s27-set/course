# Review of competency evidence

For each competency below, the indicator keys follow the evidence bullets in the pre-migration records (Git revision `bab890b`, field `observable_evidence`) in order.
Each of the 60 bullets has a corresponding indicator.
Each mapping covers the progression as a whole. A guided attempt may supply a decision that students must make themselves at a later level.
Where a bullet included several steps, judge them together when they support one decision.
The notes distinguish judgments that can draw on the same observation.
[Diagnosis](cmp/diagnose_discrepancy.md) already had four indicators and retains its pilot expectations.

The new [SET expectations](../curriculum/expectations.md) remain pending until instructors review practice opportunities and individual evidence.
The levels describe what can be observed under different conditions.
Use the [support rules](../delivery/independent-work.md) to distinguish supplied decisions from independent ones.
The [exam pilot](../assessment/competency-evidence.md) still determines which actions it samples.

- [communicate_evidence](cmp/communicate_evidence.md) — `specify_replay`, `support_recommendation`, `state_uncertainty`.
  Replay instructions serve the reader. Reproduction establishes the symptom, while this report explains how a teammate can check the claim.
- [determine_requirement](cmp/determine_requirement.md) — `match_scope`, `derive_result`, `resolve_conflict`.
  Selecting the governing clause precedes predicting a reproduction result. An unresolved conflict limits what can be claimed in that prediction.
- [evaluate_check](cmp/evaluate_check.md) — `read_check`, `find_escape`, `strengthen_check`.
  A counterexample tests the check. A system verdict needs an actual run. The third item combines revising the check, testing it on both outcomes and naming residual gaps.
- [evaluate_repairs](cmp/evaluate_repairs.md) — `predict_patches`, `compare_runs`, `judge_criteria`, `screen_candidates`, `weigh_tradeoffs`, `verify_selection`.
  Criterion verdicts supply the evidence for eligibility. A failed criterion excludes a patch, while a missing result can leave selection open. Tradeoffs apply only to eligible patches.
- [explain_transformation](cmp/explain_transformation.md) — `find_operation`, `predict_values`, `check_execution`.
  Following values inside a function differs from finding the function or matching observations across components.
- [inspect_stored_state](cmp/inspect_stored_state.md) — `select_record`, `compare_rows`, `interpret_row`.
  Record selection and retrieval support tracing. A stored row alone leaves the displayed value and the cause of a discrepancy open.
- [interpret_ci_run](cmp/interpret_ci_run.md) — `match_run`, `locate_stop`, `interpret_results`.
  Run identity also matters in deployment. Here it determines which job results can support an action, without establishing what reached the endpoint.
- [judge_compliance](cmp/judge_compliance.md) — `plan_measurement`, `judge_observations`, `bound_decision`.
  A system verdict concerns observed behavior. Check sensitivity and the relative merits of repairs require separate judgments.
- [localize_reachability_failure](cmp/localize_reachability_failure.md) — `map_endpoints`, `compare_probes`, `bound_failure`.
  Probes bound a failing segment. They need not identify the fault or justify a restart.
- [locate_code](cmp/locate_code.md) — `find_handler`, `follow_calls`, `show_responsibility`.
  The call path establishes responsibility in source. Runtime tracing asks what happened on a particular execution.
- [prepare_change](cmp/prepare_change.md) — `compare_scope`, `stage_edits`, `review_diff`.
  The initial scope comparison guides staging. The final inspection checks what a reviewer will actually receive.
- [prevent_credential_disclosure](cmp/prevent_credential_disclosure.md) — `map_exposure`, `redact_excerpt`, `respond_to_disclosure`.
  A safe excerpt supports communication. Redacting a new copy does not resolve an earlier disclosure. Use synthetic credentials throughout.
- [reconcile_metric](cmp/reconcile_metric.md) — `match_population`, `group_records`, `recompute_metric`.
  The count tests a claim about source records. A verdict against a quality threshold requires a separate criterion.
- [recover_service](cmp/recover_service.md) — `capture_baseline`, `isolate_restart`, `verify_recovery`.
  The baseline and verification reuse the same vote and database observations. One establishes the reference, the other tests continuity after intervention on a disposable stack.
- [reproduce_discrepancy](cmp/reproduce_discrepancy.md) — `predict_result`, `replay_symptom`, `find_control`.
  The cited rule supports the expected result. A working comparison narrows when the symptom occurs without establishing its cause.
- [run_known_revision](cmp/run_known_revision.md) — `identify_checkout`, `start_and_check`, `judge_readiness`.
  A local smoke test addresses readiness. It cannot establish revision identity or verify a remote deployment.
- [trace_behavior](cmp/trace_behavior.md) — `predict_boundary`, `match_events`, `compare_trace`.
  Matching events establishes a path. Explaining why a particular fault caused the divergence belongs to diagnosis.
- [verify_access_rule](cmp/verify_access_rule.md) — `choose_sessions`, `compare_attempts`, `judge_enforcement`.
  The authorized control tests whether the action works. State observations establish whether the restricted attempt changed the resource, even if its response suggests denial.
- [verify_deployment](cmp/verify_deployment.md) — `match_build`, `replay_endpoint`, `report_findings`.
  Version and behavior are independent findings. Their joint report prevents a passing scenario from filling a missing build identifier.
