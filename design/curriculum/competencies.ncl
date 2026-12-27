let r = import "../registry.ncl" in
let cmp = std.record.map (fun _ value => value.id) r.competencies in
{
  prerequisites = [
    { item = cmp.verify-deployment, requires = [
      {
        item = { unresolved = "Match revision identifiers across artifacts" },
        performance = "apply",
        reason = "Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct.",
        source = "design/competencies/cmp/verify-deployment.md#L12-L19",
      },
    ] },
    { item = cmp.verify-access-rule, requires = [
      {
        item = r.concepts.authorization.id,
        performance = "apply",
        reason = "Choosing permitted and restricted controls requires applying the action and resource rule to each actor.",
        source = "design/competencies/cmp/verify-access-rule.md#L12-L18",
      },
    ] },
    { item = cmp.locate-code, requires = [
      {
        item = { unresolved = "Follow calls from an entry point to the responsible operation" },
        performance = "apply",
        reason = "Finding the decision requires distinguishing code that forwards an input from code that acts on it.",
        source = "design/competencies/cmp/locate-code.md#L12-L18",
      },
    ] },
    { item = cmp.evaluate-check, requires = [
      {
        item = r.concepts.test-oracle.id,
        performance = "apply",
        reason = "To identify a violation that escapes a check, determine which observed values decide whether it passes.",
        source = "design/competencies/cmp/evaluate-check.md#L12-L20",
      },
    ] },
    { item = cmp.interpret-ci-run, requires = [
      {
        item = { unresolved = "Distinguish executed checks, skips and setup failures" },
        performance = "recognize",
        reason = "A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence.",
        source = "design/competencies/cmp/interpret-ci-run.md#L12-L18",
      },
    ] },
    { item = cmp.reconcile-metric, requires = [
      {
        item = { unresolved = "Identify the counting unit and group its records by ID" },
        performance = "apply",
        reason = "Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity.",
        source = "design/competencies/cmp/reconcile-metric.md#L12-L18",
      },
    ] },
    { item = cmp.diagnose-discrepancy, requires = [
      {
        item = r.competencies.trace-behavior.id,
        performance = "apply",
        reason = "The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations.",
        source = "design/competencies/cmp/diagnose-discrepancy.md#L12-L18",
      },
    ] },
  ],
  # Each target key identifies a teaching plan. Sources refer to swp-evidence.md.
  targets = {
    setup = {
      practice = [cmp.run-known-revision, cmp.explain-transformation, cmp.prepare-change],
      name = "Reproduce a working environment",
      task = "Bring up a teammate’s foundation from a clean checkout.",
      source = "Week 2, part 4",
      why = "A tool left over in one terminal can hide a missing setup step for the next developer.",
      gap = "A running instance can come from a partner’s setup.",
    },
    revision = {
      practice = [cmp.reproduce-discrepancy, cmp.run-known-revision, cmp.explain-transformation, cmp.verify-deployment, cmp.prepare-change, cmp.interpret-ci-run],
      name = "Deliver a reviewed change",
      task = "Trace a contribution from a pull request to the customer’s version.",
      source = "Week 3, part 2 and week 4, parts 3–10",
      why = "Approval and merge leave customers on the previous build until deployment.",
      gap = "A working link cannot identify who traced the stale revision or reviewed the change.",
    },
    persistence = {
      practice = [cmp.diagnose-discrepancy, cmp.inspect-stored-state, cmp.recover-service],
      name = "Protect application state",
      task = "Replace a service without losing customer records.",
      source = "Week 5, parts 3–5 · assumed configuration incident",
      why = "A restart can conceal a missing mount until the team replaces the container.",
      gap = "Surviving data does not show that the student can predict the effect of a changed mount.",
    },
    staging = {
      practice = [cmp.trace-behavior, cmp.verify-deployment, cmp.localize-reachability-failure],
      name = "Verify a release across hosts",
      task = "Diagnose a customer’s unreachable staging build.",
      source = "Week 4, parts 3–10",
      why = "A local smoke test bypasses parts of the customer’s network path.",
      gap = "External success can follow a supplied patch without locating the failed hop.",
    },
    access = {
      practice = [cmp.reproduce-discrepancy, cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.explain-transformation, cmp.verify-access-rule],
      name = "Diagnose access decisions",
      task = "Investigate a denied customer action while preserving other users’ restrictions.",
      source = "Weeks 6–7, parts 2–8 · assumed trial incident",
      why = "Confusing a missing session with denied ownership can lead to relaxing a valid restriction.",
      gap = "Passing allowed and denied cases does not establish interpretation of a new request.",
    },
    handler = {
      practice = [cmp.reproduce-discrepancy, cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.explain-transformation, cmp.locate-code],
      name = "Trace a service decision",
      task = "Locate the branch that misclassifies a valid vote.",
      source = "Week 5, parts 3–5 and weeks 6–7, parts 2–8",
      why = "The caller and runtime input distinguish handler errors from a faulty service rule.",
      gap = "A passing regression test leaves breakpoint choice, caller inspection and interpretation unseen.",
    },
    count = {
      practice = [cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.evaluate-repairs, cmp.judge-compliance, cmp.evaluate-check, cmp.inspect-stored-state, cmp.locate-code, cmp.reconcile-metric],
      name = "Reconcile stored data with a requirement",
      task = "Correct a customer metric after the counting rule changes.",
      source = "Week 4, parts 3–10 · assumed acceptance change",
      why = "A plausible total can hide a vote credited to the wrong choice.",
      gap = "The local replays show neither a deployed repair nor a debugger stop. An API result alone cannot establish inspection of stored choices.",
    },
    quality = {
      practice = [cmp.evaluate-repairs, cmp.judge-compliance, cmp.evaluate-check, cmp.interpret-ci-run],
      name = "Evaluate release evidence",
      task = "Decide which acceptance claims a green build supports.",
      source = "Week 4, parts 3–10",
      why = "The workflow may omit a failing journey even when every executed test passes.",
      gap = "An improved workflow does not show that the student independently found the missing case.",
    },
    telemetry = {
      practice = [cmp.trace-behavior, cmp.judge-compliance, cmp.reconcile-metric],
      name = "Interpret operational evidence",
      task = "Report the extent of a customer incident and the limits of a load trial.",
      source = "Weeks 6–7, parts 2–8 · assumed support task",
      why = "Several log events can describe one failure and one workload can hide a bottleneck.",
      gap = "A selected log entry alone cannot establish deduplication or workload judgment.",
    },
    workshop = {
      practice = [cmp.reproduce-discrepancy, cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.evaluate-repairs, cmp.judge-compliance, cmp.evaluate-check, cmp.communicate-evidence],
      name = "Diagnose a supplied incident and justify a repair",
      task = "Hand a maintainer a repeatable failure, diagnosis and verified repair.",
      source = "Weeks 6–7, parts 2–8 · simulated maintenance handover",
      why = "A comparison case lets another developer check whether the explanation predicts both results.",
      gap = "A patch can pass both original cases without the student showing why a competing repair fails. Compare how graders distinguish these performances.",
    },
    defense = {
      practice = [cmp.diagnose-discrepancy, cmp.evaluate-repairs, cmp.communicate-evidence],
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
      "CHECK@LAB-03//EX-02//recovery-demo" = ["Proposed", "Sample"],
      "CHECK@LAB-03//EX-04//mount-demo" = ["Proposed", "Sample"],
    },
    staging = {
      "CHECK@LAB-04//EX-01//build-demo" = ["Proposed", "Sample"],
      "CHECK@LAB-04//EX-03//route-demo" = ["Proposed", "Sample"],
    },
  },

  pilot = {
    "CHECK@LAB-07//EX-01//baseline-check" = ["Proposed", "Practice"],
    "CHECK@LAB-07//EX-02//filter-demo" = ["Agreed", "Sample"],
    "CHECK@LAB-07//EX-04//repeat-demo" = ["Agreed", "Sample"],
    "CHECK@LAB-07//EX-03//replay-demo" = ["Proposed", "Sample"],
    "CHECK@LAB-07//EX-04//claim" = ["Proposed", "Practice"],
    api-filter = ["Agreed", "Result"],
    api-count = ["Agreed", "Result"],
    report = ["Agreed", "Completeness"],
    quiz = ["Proposed", "Quiz"],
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
  check-targets = {
    revision-sample = [cmp.run-known-revision],
    persistence-sample = [cmp.run-known-revision],
    staging-sample = [cmp.run-known-revision],
    access-sample = [cmp.run-known-revision],
    handler-sample = [cmp.trace-behavior],
    count-sample = [cmp.trace-behavior],
    quality-sample = [cmp.trace-behavior],
    telemetry-sample = [cmp.trace-behavior],
    setup-criterion = [cmp.run-known-revision, cmp.explain-transformation],
    revision-criterion = [cmp.verify-deployment],
    persistence-criterion = [cmp.diagnose-discrepancy, cmp.inspect-stored-state],
    staging-criterion = [cmp.verify-deployment, cmp.localize-reachability-failure],
    access-criterion = [cmp.verify-access-rule],
    handler-criterion = [cmp.trace-behavior, cmp.explain-transformation],
    count-criterion = [cmp.trace-behavior, cmp.judge-compliance, cmp.inspect-stored-state, cmp.reconcile-metric],
    quality-criterion = [cmp.evaluate-check, cmp.interpret-ci-run],
    telemetry-criterion = [cmp.trace-behavior, cmp.judge-compliance, cmp.reconcile-metric],
    "CHECK@LAB-03//EX-02//recovery-demo" = [cmp.recover-service],
    "CHECK@LAB-03//EX-04//mount-demo" = [cmp.diagnose-discrepancy, cmp.inspect-stored-state],
    "CHECK@LAB-04//EX-01//build-demo" = [cmp.verify-deployment],
    "CHECK@LAB-04//EX-03//route-demo" = [cmp.trace-behavior, cmp.localize-reachability-failure],
    "CHECK@LAB-07//EX-01//baseline-check" = [cmp.run-known-revision],
    "CHECK@LAB-07//EX-02//filter-demo" = [cmp.trace-behavior, cmp.inspect-stored-state, cmp.reconcile-metric],
    "CHECK@LAB-07//EX-04//repeat-demo" = [cmp.evaluate-repairs, cmp.judge-compliance],
    "CHECK@LAB-07//EX-03//replay-demo" = [cmp.diagnose-discrepancy, cmp.reconcile-metric],
    "CHECK@LAB-07//EX-04//claim" = [cmp.evaluate-check],
    api-filter = [cmp.judge-compliance],
    api-count = [cmp.judge-compliance, cmp.reconcile-metric],
    report = [cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.communicate-evidence],
    quiz = [cmp.evaluate-check],
    debug-visit = [cmp.trace-behavior, cmp.explain-transformation],
    investigation = [cmp.reproduce-discrepancy, cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.communicate-evidence],
    submission = [cmp.evaluate-repairs, cmp.judge-compliance, cmp.evaluate-check, cmp.communicate-evidence],
    response = [cmp.diagnose-discrepancy, cmp.evaluate-repairs, cmp.communicate-evidence],
  },

  # What remains open even if the proposed checks succeed.
  gaps = {
    "%{cmp.reproduce-discrepancy}" = "One assigned incident leaves reproduction in a different environment untested.",
    "%{cmp.trace-behavior}" = "The exam samples one boundary. A matched log does not show that the student can trace a database write.",
    "%{cmp.diagnose-discrepancy}" = "Distinguishing two causes from matched observations cannot establish unaided discovery of a known fault.",
    "%{cmp.evaluate-repairs}" = "Recognizing a reversal cannot justify a verdict. Every exam incident has a qualifying repair, so rejecting both remains untested.",
    "%{cmp.judge-compliance}" = "A verdict on supplied criteria leaves other workloads and quality attributes open.",
    "%{cmp.evaluate-check}" = "Both repairs can pass a known example. Even a check that distinguishes them leaves other inputs untested.",
    "%{cmp.run-known-revision}" = "A guided checkout can succeed without the student noticing a revision mismatch.",
    "%{cmp.explain-transformation}" = "Showing a value after a hint leaves independent prediction through code untested.",
    "%{cmp.verify-deployment}" = "A student may verify a link without matching the reviewed, tested and running revisions.",
    "%{cmp.prepare-change}" = "A guided patch can include unrelated edits. No individual staging decision is checked.",
    "%{cmp.communicate-evidence}" = "The exam requires explanations. A teammate’s ability to replay the handover remains untested.",
    "%{cmp.inspect-stored-state}" = "The student may follow a supplied lookup or trace a different boundary in the exam.",
    "%{cmp.localize-reachability-failure}" = "A guided demonstration can supply the next probe and its location.",
    "%{cmp.verify-access-rule}" = "Explaining a denial leaves the legitimate owner’s access and resulting state unchecked.",
    "%{cmp.locate-code}" = "Tracing a disclosed line leaves independent search for a responsibility outside the diff unobserved.",
    "%{cmp.interpret-ci-run}" = "A green run can be explained without distinguishing a skipped job from a failed one.",
    "%{cmp.recover-service}" = "Supplied probes can carry the student through recovery without an independent choice.",
    "%{cmp.prevent-credential-disclosure}" = "No scheduled check asks the student to identify an exposed secret and decide what to revoke.",
    "%{cmp.reconcile-metric}" = "Correct counts can come from supplied repairs without reconciling the metric with individual records.",
    "%{cmp.determine-requirement}" = "Using a supplied rule leaves selection between conflicting versions untested.",
  },

  # Initial review of decisions in the weekly prompts. Each row applies only to
  # the named targets. Multiple stages may occur in one investigation.
  progression = {
    setup = [
      ["Unknown support", [cmp.run-known-revision, cmp.explain-transformation], "Students locate the tool and run the supplied tally in a fresh shell. The lecture asks for a prediction. Who selects the diagnostic step is unspecified."],
      ["Guided practice", [cmp.prepare-change], "Students follow the patch and review procedure. Selecting the edits to stage remains open."],
    ],
    revision = [
      ["Unknown support", [cmp.reproduce-discrepancy, cmp.run-known-revision, cmp.explain-transformation], "Students predict the tally and trace the wrong link through branch history. The plan names the comparison."],
      ["Unknown support", [cmp.verify-deployment, cmp.prepare-change, cmp.interpret-ci-run], "Students check the diff and supplied workflow, compare main with staging and explain the stale page. Independent choice of probes is unspecified."],
    ],
    persistence = [
      ["Modelling", [cmp.recover-service], "Staff model forced termination only as an emergency fallback."],
      ["Guided practice", [cmp.recover-service], "Students identify the hung service and use prepared probes to show recovery without a database reset."],
      ["Guided practice", [cmp.inspect-stored-state, cmp.diagnose-discrepancy], "Staff supply the lookup, replacement command and patch. Students predict whether the same vote survives restart and replacement, then explain the result from the mount path. The changed-volume prompt supplies the inspection command."],
    ],
    staging = [
      ["Guided practice", [cmp.verify-deployment], "Students compare the supplied release ID with the running build and explain why the checkout alone is insufficient."],
      ["Guided practice", [cmp.trace-behavior, cmp.localize-reachability-failure], "Staff specify hosts and probes. Students predict reachability and explain failures using the binding. Only the proposed laptop-only failure prompt asks them to choose the next check."],
    ],
    access = [
      ["Guided practice", [cmp.explain-transformation], "Students step through a session check before choosing a breakpoint for a different teacher."],
      ["Unknown support", [cmp.reproduce-discrepancy, cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.verify-access-rule], "Students match the response to an event, inspect ownership and verify both teachers after a supplied fix. The plan specifies the cases and observations."],
    ],
    handler = [
      ["Unknown support", [cmp.reproduce-discrepancy, cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.explain-transformation, cmp.locate-code], "Students trace the status to a branch, then choose a breakpoint for a switch after closure and verify rejection. The plan names the open flag and caller."],
    ],
    count = [
      ["Independent attempt", [cmp.inspect-stored-state, cmp.reconcile-metric], "Before hints, students predict the tally and select poll and voter filters using a lookup for another voter. The prompt names Ana and the control poll. Students show which row changed and explain which choice counts."],
      ["Guided practice", [cmp.trace-behavior, cmp.inspect-stored-state, cmp.locate-code, cmp.reconcile-metric], "Students use the supplied join, local server event and source to reconcile the changed choice with the refreshed result."],
      ["Guided practice", [cmp.diagnose-discrepancy, cmp.reconcile-metric], "Students predict different stored choices under competing explanations and compare grouped SQL with the read-only replay."],
      ["Guided practice", [cmp.evaluate-repairs, cmp.judge-compliance, cmp.evaluate-check], "Students compare two functions on matched inputs and explain why a total can pass despite a wrong split. The visible example may supply the distinguishing pair."],
    ],
    quality = [
      ["Unknown support", [cmp.evaluate-repairs, cmp.judge-compliance, cmp.evaluate-check, cmp.interpret-ci-run], "Students explain why a total-only test passes, adapt the assertion and justify a repair using both switch directions. The plan supplies the repairs and comparison cases."],
    ],
    telemetry = [
      ["Unknown support", [cmp.trace-behavior, cmp.judge-compliance, cmp.reconcile-metric], "Students compare success with timeout, explain duplicate errors and judge a supplied workload against 99%. The prompt specifies the request ID and timing boundary."],
    ],
    workshop = [
      ["Independent assessment", [cmp.reproduce-discrepancy, cmp.trace-behavior, cmp.diagnose-discrepancy, cmp.communicate-evidence], "Students choose a boundary, predict how competing causes differ and explain both cases in a supervised report. They identify an observation that would contradict their explanation. No particular lookup is required."],
      ["Independent assessment", [cmp.evaluate-repairs, cmp.judge-compliance, cmp.evaluate-check, cmp.communicate-evidence], "Students choose a distinguishing input, test supplied repairs and explain verdicts and limits against supplied criteria."],
    ],
    defense = [
      ["Independent assessment", [cmp.diagnose-discrepancy, cmp.evaluate-repairs, cmp.communicate-evidence], "Students justify both predictions aloud before running a changed case, independently choose and interpret one check and explain the next. A choice supplied by a hint needs a fresh independent demonstration."],
    ],
  },
}
