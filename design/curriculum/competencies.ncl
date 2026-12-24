let r = import "../registry.ncl" in
let cmp = r.competencies in
let pilot_outcomes = r.outcomes.plan_007 in
{
  # Each target key identifies a teaching plan. Sources refer to swp-evidence.md.
  targets = {
    setup = {
      practice = [cmp.run_known_revision, cmp.explain_transformation, cmp.prepare_change],
      name = "Reproduce a working environment",
      task = "Bring up a teammate’s foundation from a clean checkout.",
      source = "Week 2, part 4",
      why = "A tool left over in one terminal can hide a missing setup step for the next developer.",
      gap = "A running instance can come from a partner’s setup.",
    },
    revision = {
      practice = [cmp.reproduce_discrepancy, cmp.run_known_revision, cmp.explain_transformation, cmp.verify_deployment, cmp.prepare_change, cmp.interpret_ci_run],
      name = "Deliver a reviewed change",
      task = "Trace a contribution from a pull request to the customer’s version.",
      source = "Week 3, part 2 and week 4, parts 3–10",
      why = "Approval and merge leave customers on the previous build until deployment.",
      gap = "A working link cannot identify who traced the stale revision or reviewed the change.",
    },
    persistence = {
      practice = [cmp.diagnose_discrepancy, cmp.inspect_stored_state, cmp.recover_service],
      name = "Protect application state",
      task = "Replace a service without losing customer records.",
      source = "Week 5, parts 3–5 · assumed configuration incident",
      why = "A restart can conceal a missing mount until the team replaces the container.",
      gap = "Surviving data does not show that the student can predict the effect of a changed mount.",
    },
    staging = {
      practice = [cmp.trace_behavior, cmp.verify_deployment, cmp.localize_reachability_failure],
      name = "Verify a release across hosts",
      task = "Diagnose a customer’s unreachable staging build.",
      source = "Week 4, parts 3–10",
      why = "A local smoke test bypasses parts of the customer’s network path.",
      gap = "External success can follow a supplied patch without locating the failed hop.",
    },
    access = {
      practice = [cmp.reproduce_discrepancy, cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.explain_transformation, cmp.verify_access_rule],
      name = "Diagnose access decisions",
      task = "Investigate a denied customer action while preserving other users’ restrictions.",
      source = "Weeks 6–7, parts 2–8 · assumed trial incident",
      why = "Confusing a missing session with denied ownership can lead to relaxing a valid restriction.",
      gap = "Passing allowed and denied cases does not establish interpretation of a new request.",
    },
    handler = {
      practice = [cmp.reproduce_discrepancy, cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.explain_transformation, cmp.locate_code],
      name = "Trace a service decision",
      task = "Locate the branch that misclassifies a valid vote.",
      source = "Week 5, parts 3–5 and weeks 6–7, parts 2–8",
      why = "The caller and runtime input distinguish handler errors from a faulty service rule.",
      gap = "A passing regression test leaves breakpoint choice, caller inspection and interpretation unseen.",
    },
    count = {
      practice = [cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.evaluate_repairs, cmp.judge_compliance, cmp.evaluate_check, cmp.inspect_stored_state, cmp.locate_code, cmp.reconcile_metric],
      name = "Reconcile stored data with a requirement",
      task = "Correct a customer metric after the counting rule changes.",
      source = "Week 4, parts 3–10 · assumed acceptance change",
      why = "A plausible total can hide a vote credited to the wrong choice.",
      gap = "The local replays show neither a deployed repair nor a debugger stop. An API result alone cannot establish inspection of stored choices.",
    },
    quality = {
      practice = [cmp.evaluate_repairs, cmp.judge_compliance, cmp.evaluate_check, cmp.interpret_ci_run],
      name = "Evaluate release evidence",
      task = "Decide which acceptance claims a green build supports.",
      source = "Week 4, parts 3–10",
      why = "The workflow may omit a failing journey even when every executed test passes.",
      gap = "An improved workflow does not show that the student independently found the missing case.",
    },
    telemetry = {
      practice = [cmp.trace_behavior, cmp.judge_compliance, cmp.reconcile_metric],
      name = "Interpret operational evidence",
      task = "Report the extent of a customer incident and the limits of a load trial.",
      source = "Weeks 6–7, parts 2–8 · assumed support task",
      why = "Several log events can describe one failure and one workload can hide a bottleneck.",
      gap = "A selected log entry alone cannot establish deduplication or workload judgment.",
    },
    workshop = {
      practice = [cmp.reproduce_discrepancy, cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.evaluate_repairs, cmp.judge_compliance, cmp.evaluate_check, cmp.communicate_evidence],
      name = "Diagnose a supplied incident and justify a repair",
      task = "Hand a maintainer a repeatable failure, diagnosis and verified repair.",
      source = "Weeks 6–7, parts 2–8 · simulated maintenance handover",
      why = "A comparison case lets another developer check whether the explanation predicts both results.",
      gap = "A patch can pass both original cases without the student showing why a competing repair fails. Compare how graders distinguish these performances.",
    },
    defense = {
      practice = [cmp.diagnose_discrepancy, cmp.evaluate_repairs, cmp.communicate_evidence],
      name = "Revise a diagnosis under questioning",
      task = "Respond when a maintainer reports conflicting evidence.",
      source = "Weeks 6–7, parts 2–8 · assumed handover question",
      why = "A changed observation can invalidate the original explanation and redirect the investigation.",
      gap = "Interpreting a trace after a hint leaves independent check selection unobserved. The exam pilot tests whether students can choose a check independently within the slot.",
    },
  },

  profiles = {
    routine = "In a familiar application with changed inputs, choose the operation, target and interpretation independently. Use the wiki for syntax and supplied diagrams, queries, tests and patches. Ask for environment recovery help only.",
    workshop = "Investigate individually under supervision with supplied references and conventional tools. You may already know the cause and consult all diffs throughout. No AI assistance, peer help or sharing exam work.",
    defense = "Use the frozen submission under the same independence rules. You may consult all diffs. Explain both repair predictions aloud before running the changed case. Distinguish independent choices from responses after hints.",
  },

  # Classifications apply to the specific pilot checks, separate from course rules.
  checks = {
    persistence = {
      recovery-demo = ["Proposed", "Sample"],
      mount-demo = ["Proposed", "Sample"],
    },
    staging = {
      build-demo = ["Proposed", "Sample"],
      route-demo = ["Proposed", "Sample"],
    },
  },

  pilot = {
    baseline-check = ["Proposed", "Practice"],
    filter-demo = ["Agreed", "Sample"],
    repeat-demo = ["Agreed", "Sample"],
    replay-demo = ["Proposed", "Sample"],
    claim = ["Proposed", "Practice"],
    api-filter = ["Agreed", "Result"],
    api-count = ["Agreed", "Result"],
    report = ["Agreed", "Completeness"],
    quiz = ["Proposed", "Quiz"],
  },

  extra_competencies = {
    "%{pilot_outcomes.trace_vote}" = ["telemetry"],
    "%{pilot_outcomes.distinguish_faults}" = ["quality"],
    "%{pilot_outcomes.evaluate_candidates}" = ["quality"],
    "%{pilot_outcomes.vary_case}" = ["quality"],
  },

  final = [
    {
      id = "investigation",
      target = "workshop",
      title = "Investigation and explanation",
      criterion = "Report the starting state, failure and working comparison against the rule. Give two causes that fit the symptom alone and predict a different observation for each. Match observations across a relevant boundary for the same input. Explain why the evidence supports one cause, how it accounts for both cases and what observation would contradict it.",
    },
    {
      id = "submission",
      target = "workshop",
      title = "Patch comparison and verification",
      criterion = "Give verdicts and limits for the supplied quality criteria. Explain each patch against the requirements. Test two from the same baseline on a distinguishing input. Show how a stronger check detects a missed violation and accepts a compliant result. Submit the applied repair and report expected and observed results for both original cases before and after repair.",
    },
    {
      id = "response",
      target = "defense",
      title = "Live reasoning on a changed case",
      criterion = "Reproduce the decisive observation. Explain aloud what each repair would do and why before running the changed case. Independently choose, run and interpret a check. Explain what different outcomes of the next check would mean. Record any hints separately.",
    },
  ],

  # Map the specific action or result, which may cover only part of a problem.
  check_targets = {
    revision-sample = [cmp.run_known_revision],
    persistence-sample = [cmp.run_known_revision],
    staging-sample = [cmp.run_known_revision],
    access-sample = [cmp.run_known_revision],
    handler-sample = [cmp.trace_behavior],
    count-sample = [cmp.trace_behavior],
    quality-sample = [cmp.trace_behavior],
    telemetry-sample = [cmp.trace_behavior],
    setup-criterion = [cmp.run_known_revision, cmp.explain_transformation],
    revision-criterion = [cmp.verify_deployment],
    persistence-criterion = [cmp.diagnose_discrepancy, cmp.inspect_stored_state],
    staging-criterion = [cmp.verify_deployment, cmp.localize_reachability_failure],
    access-criterion = [cmp.verify_access_rule],
    handler-criterion = [cmp.trace_behavior, cmp.explain_transformation],
    count-criterion = [cmp.trace_behavior, cmp.judge_compliance, cmp.inspect_stored_state, cmp.reconcile_metric],
    quality-criterion = [cmp.evaluate_check, cmp.interpret_ci_run],
    telemetry-criterion = [cmp.trace_behavior, cmp.judge_compliance, cmp.reconcile_metric],
    recovery-demo = [cmp.recover_service],
    mount-demo = [cmp.diagnose_discrepancy, cmp.inspect_stored_state],
    build-demo = [cmp.verify_deployment],
    route-demo = [cmp.trace_behavior, cmp.localize_reachability_failure],
    baseline-check = [cmp.run_known_revision],
    filter-demo = [cmp.trace_behavior, cmp.inspect_stored_state, cmp.reconcile_metric],
    repeat-demo = [cmp.evaluate_repairs, cmp.judge_compliance],
    replay-demo = [cmp.diagnose_discrepancy, cmp.reconcile_metric],
    claim = [cmp.evaluate_check],
    api-filter = [cmp.judge_compliance],
    api-count = [cmp.judge_compliance, cmp.reconcile_metric],
    report = [cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.communicate_evidence],
    quiz = [cmp.evaluate_check],
    debug-visit = [cmp.trace_behavior, cmp.explain_transformation],
    investigation = [cmp.reproduce_discrepancy, cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.communicate_evidence],
    submission = [cmp.evaluate_repairs, cmp.judge_compliance, cmp.evaluate_check, cmp.communicate_evidence],
    response = [cmp.diagnose_discrepancy, cmp.evaluate_repairs, cmp.communicate_evidence],
  },

  # What remains open even if the proposed checks succeed.
  gaps = {
    "%{cmp.reproduce_discrepancy}" = "One assigned incident leaves reproduction in a different environment untested.",
    "%{cmp.trace_behavior}" = "The exam samples one boundary. A matched log does not show that the student can trace a database write.",
    "%{cmp.diagnose_discrepancy}" = "Distinguishing two causes from matched observations cannot establish unaided discovery of a known fault.",
    "%{cmp.evaluate_repairs}" = "Recognizing a reversal cannot justify a verdict. Every exam incident has a qualifying repair, so rejecting both remains untested.",
    "%{cmp.judge_compliance}" = "A verdict on supplied criteria leaves other workloads and quality attributes open.",
    "%{cmp.evaluate_check}" = "Both repairs can pass a known example. Even a check that distinguishes them leaves other inputs untested.",
    "%{cmp.run_known_revision}" = "A guided checkout can succeed without the student noticing a revision mismatch.",
    "%{cmp.explain_transformation}" = "Showing a value after a hint leaves independent prediction through code untested.",
    "%{cmp.verify_deployment}" = "A student may verify a link without matching the reviewed, tested and running revisions.",
    "%{cmp.prepare_change}" = "A guided patch can include unrelated edits. No individual staging decision is checked.",
    "%{cmp.communicate_evidence}" = "The exam requires explanations. A teammate’s ability to replay the handover remains untested.",
    "%{cmp.inspect_stored_state}" = "The student may follow a supplied lookup or trace a different boundary in the exam.",
    "%{cmp.localize_reachability_failure}" = "A guided demonstration can supply the next probe and its location.",
    "%{cmp.verify_access_rule}" = "Explaining a denial leaves the legitimate owner’s access and resulting state unchecked.",
    "%{cmp.locate_code}" = "Tracing a disclosed line leaves independent search for a responsibility outside the diff unobserved.",
    "%{cmp.interpret_ci_run}" = "A green run can be explained without distinguishing a skipped job from a failed one.",
    "%{cmp.recover_service}" = "Supplied probes can carry the student through recovery without an independent choice.",
    "%{cmp.prevent_credential_disclosure}" = "No scheduled check asks the student to identify an exposed secret and decide what to revoke.",
    "%{cmp.reconcile_metric}" = "Correct counts can come from supplied repairs without reconciling the metric with individual records.",
    "%{cmp.determine_requirement}" = "Using a supplied rule leaves selection between conflicting versions untested.",
  },

  # Initial review of decisions in the weekly prompts. Each row applies only to
  # the named targets. Multiple stages may occur in one investigation.
  progression = {
    setup = [
      ["Unknown support", [cmp.run_known_revision, cmp.explain_transformation], "Students locate the tool and run the supplied tally in a fresh shell. The lecture asks for a prediction. Who selects the diagnostic step is unspecified."],
      ["Guided practice", [cmp.prepare_change], "Students follow the patch and review procedure. Selecting the edits to stage remains open."],
    ],
    revision = [
      ["Unknown support", [cmp.reproduce_discrepancy, cmp.run_known_revision, cmp.explain_transformation], "Students predict the tally and trace the wrong link through branch history. The plan names the comparison."],
      ["Unknown support", [cmp.verify_deployment, cmp.prepare_change, cmp.interpret_ci_run], "Students check the diff and supplied workflow, compare main with staging and explain the stale page. Independent choice of probes is unspecified."],
    ],
    persistence = [
      ["Modelling", [cmp.recover_service], "Staff model forced termination only as an emergency fallback."],
      ["Guided practice", [cmp.recover_service], "Students identify the hung service and use prepared probes to show recovery without a database reset."],
      ["Guided practice", [cmp.inspect_stored_state, cmp.diagnose_discrepancy], "Staff supply the lookup, replacement command and patch. Students predict whether the same vote survives restart and replacement, then explain the result from the mount path. The changed-volume prompt supplies the inspection command."],
    ],
    staging = [
      ["Guided practice", [cmp.verify_deployment], "Students compare the supplied release ID with the running build and explain why the checkout alone is insufficient."],
      ["Guided practice", [cmp.trace_behavior, cmp.localize_reachability_failure], "Staff specify hosts and probes. Students predict reachability and explain failures using the binding. Only the proposed laptop-only failure prompt asks them to choose the next check."],
    ],
    access = [
      ["Guided practice", [cmp.explain_transformation], "Students step through a session check before choosing a breakpoint for a different teacher."],
      ["Unknown support", [cmp.reproduce_discrepancy, cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.verify_access_rule], "Students match the response to an event, inspect ownership and verify both teachers after a supplied fix. The plan specifies the cases and observations."],
    ],
    handler = [
      ["Unknown support", [cmp.reproduce_discrepancy, cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.explain_transformation, cmp.locate_code], "Students trace the status to a branch, then choose a breakpoint for a switch after closure and verify rejection. The plan names the open flag and caller."],
    ],
    count = [
      ["Independent attempt", [cmp.inspect_stored_state, cmp.reconcile_metric], "Before hints, students predict the tally and select poll and voter filters using a lookup for another voter. The prompt names Ana and the control poll. Students show which row changed and explain which choice counts."],
      ["Guided practice", [cmp.trace_behavior, cmp.inspect_stored_state, cmp.locate_code, cmp.reconcile_metric], "Students use the supplied join, local server event and source to reconcile the changed choice with the refreshed result."],
      ["Guided practice", [cmp.diagnose_discrepancy, cmp.reconcile_metric], "Students predict different stored choices under competing explanations and compare grouped SQL with the read-only replay."],
      ["Guided practice", [cmp.evaluate_repairs, cmp.judge_compliance, cmp.evaluate_check], "Students compare two functions on matched inputs and explain why a total can pass despite a wrong split. The visible example may supply the distinguishing pair."],
    ],
    quality = [
      ["Unknown support", [cmp.evaluate_repairs, cmp.judge_compliance, cmp.evaluate_check, cmp.interpret_ci_run], "Students explain why a total-only test passes, adapt the assertion and justify a repair using both switch directions. The plan supplies the repairs and comparison cases."],
    ],
    telemetry = [
      ["Unknown support", [cmp.trace_behavior, cmp.judge_compliance, cmp.reconcile_metric], "Students compare success with timeout, explain duplicate errors and judge a supplied workload against 99%. The prompt specifies the request ID and timing boundary."],
    ],
    workshop = [
      ["Independent assessment", [cmp.reproduce_discrepancy, cmp.trace_behavior, cmp.diagnose_discrepancy, cmp.communicate_evidence], "Students choose a boundary, predict how competing causes differ and explain both cases in a supervised report. They identify an observation that would contradict their explanation. No particular lookup is required."],
      ["Independent assessment", [cmp.evaluate_repairs, cmp.judge_compliance, cmp.evaluate_check, cmp.communicate_evidence], "Students choose a distinguishing input, test supplied repairs and explain verdicts and limits against supplied criteria."],
    ],
    defense = [
      ["Independent assessment", [cmp.diagnose_discrepancy, cmp.evaluate_repairs, cmp.communicate_evidence], "Students justify both predictions aloud before running a changed case, independently choose and interpret one check and explain the next. A choice supplied by a hint needs a fresh independent demonstration."],
    ],
  },
}
