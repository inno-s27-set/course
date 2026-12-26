# Review of competency evidence

For each competency below, the indicator keys follow the evidence bullets in the pre-migration records (Git revision `bab890b`, field `observable_evidence`) in order.
Each of the 60 bullets has a corresponding indicator.
Each mapping covers the progression as a whole.
A guided attempt may supply a decision that students must make themselves at a later level.
Where a bullet included several steps, judge them together when they support one decision.
The notes distinguish judgments that can draw on the same observation.
[Diagnosis](cmp/diagnose-discrepancy.md) already had four indicators and retains its pilot expectations.

The new [SET expectations](../curriculum/expectations.md) remain pending until instructors review practice opportunities and individual evidence.
The levels describe what can be observed under different conditions.
Use the [support rules](../delivery/independent-work.md) to distinguish supplied decisions from independent ones.
The [exam pilot](../assessment/competency-evidence.md) still determines which actions it samples.

- [communicate-evidence](cmp/communicate-evidence.md) — `specify-replay`, `support-recommendation`, `state-uncertainty`.
  Replay instructions serve the reader.
  Reproduction establishes the symptom, while this report explains how a teammate can check the claim.
- [determine-requirement](cmp/determine-requirement.md) — `match-scope`, `derive-result`, `resolve-conflict`.
  Selecting the governing clause precedes predicting a reproduction result.
  An unresolved conflict limits what can be claimed in that prediction.
- [evaluate-check](cmp/evaluate-check.md) — `read-check`, `find-escape`, `strengthen-check`.
  A counterexample tests the check.
  A system verdict needs an actual run.
  The third item combines revising the check, testing it on both outcomes and naming residual gaps.
- [evaluate-repairs](cmp/evaluate-repairs.md) — `predict-patches`, `compare-runs`, `judge-criteria`, `screen-candidates`, `weigh-tradeoffs`, `verify-selection`.
  Criterion verdicts supply the evidence for eligibility.
  A failed criterion excludes a patch, while a missing result can leave selection open.
  Tradeoffs apply only to eligible patches.
- [explain-transformation](cmp/explain-transformation.md) — `find-operation`, `predict-values`, `check-execution`.
  Following values inside a function differs from finding the function or matching observations across components.
- [inspect-stored-state](cmp/inspect-stored-state.md) — `select-record`, `compare-rows`, `interpret-row`.
  Record selection and retrieval support tracing.
  A stored row alone leaves the displayed value and the cause of a discrepancy open.
- [interpret-ci-run](cmp/interpret-ci-run.md) — `match-run`, `locate-stop`, `interpret-results`.
  Run identity also matters in deployment.
  Here it determines which job results can support an action, without establishing what reached the endpoint.
- [judge-compliance](cmp/judge-compliance.md) — `plan-measurement`, `judge-observations`, `bound-decision`.
  A system verdict concerns observed behavior.
  Check sensitivity and the relative merits of repairs require separate judgments.
- [localize-reachability-failure](cmp/localize-reachability-failure.md) — `map-endpoints`, `compare-probes`, `bound-failure`.
  Probes bound a failing segment.
  They need not identify the fault or justify a restart.
- [locate-code](cmp/locate-code.md) — `find-handler`, `follow-calls`, `show-responsibility`.
  The call path establishes responsibility in source.
  Runtime tracing asks what happened on a particular execution.
- [prepare-change](cmp/prepare-change.md) — `compare-scope`, `stage-edits`, `review-diff`.
  The initial scope comparison guides staging.
  The final inspection checks what a reviewer will actually receive.
- [prevent-credential-disclosure](cmp/prevent-credential-disclosure.md) — `map-exposure`, `redact-excerpt`, `respond-to-disclosure`.
  A safe excerpt supports communication.
  Redacting a new copy does not resolve an earlier disclosure.
  Use synthetic credentials throughout.
- [reconcile-metric](cmp/reconcile-metric.md) — `match-population`, `group-records`, `recompute-metric`.
  The count tests a claim about source records.
  A verdict against a quality threshold requires a separate criterion.
- [recover-service](cmp/recover-service.md) — `capture-baseline`, `isolate-restart`, `verify-recovery`.
  The baseline and verification reuse the same vote and database observations.
  One establishes the reference, the other tests continuity after intervention on a disposable stack.
- [reproduce-discrepancy](cmp/reproduce-discrepancy.md) — `predict-result`, `replay-symptom`, `find-control`.
  The cited rule supports the expected result.
  A working comparison narrows when the symptom occurs without establishing its cause.
- [run-known-revision](cmp/run-known-revision.md) — `identify-checkout`, `start-and-check`, `judge-readiness`.
  A local smoke test addresses readiness.
  It cannot establish revision identity or verify a remote deployment.
- [trace-behavior](cmp/trace-behavior.md) — `predict-boundary`, `match-events`, `compare-trace`.
  Matching events establishes a path.
  Explaining why a particular fault caused the divergence belongs to diagnosis.
- [verify-access-rule](cmp/verify-access-rule.md) — `choose-sessions`, `compare-attempts`, `judge-enforcement`.
  The authorized control tests whether the action works.
  State observations establish whether the restricted attempt changed the resource, even if its response suggests denial.
- [verify-deployment](cmp/verify-deployment.md) — `match-build`, `replay-endpoint`, `report-findings`.
  Version and behavior are independent findings.
  Their joint report prevents a passing scenario from filling a missing build identifier.
