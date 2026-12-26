let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-10/plan.ncl" in
let lecture = "lectures/lecture-10/session.ncl" in
let ex = fun n => "labs/lab-10/lab/exercises/exercise-0%{n}/README.md" in
let point = fun loc label => { plan = "PLAN-10", location = loc, anchor = label } in
let start = point "quiz" "QUIZ-10" & { timing = "quiz-start" } in
let end = point "exam" "Week 10 boundary" & { timing = "week-end" } in
let event = fun pos src target role_ level aid task help =>
  {
    at = pos,
    source = src,
    item = target,
    role = role_,
    performance = level,
    guidance = aid,
    scope = task,
    support = help,
    evidence = "planned"
  }
in
let quiz = fun n target level task =>
  event
    start
    "assessment/quizzes/quiz/QUIZ-10.ncl · check %{n}"
    target
    "check"
    level
    "independent"
    task
    "Printed choices under design/assessment/assessment.md#L166-L178. No tool execution."
in
let review = fun pos src kind extent targets topic note =>
  {
    through = pos,
    source = src,
    evidence = kind,
    status = extent,
    items = targets,
    scope = topic,
    limits = note
  }
in
let setup = "labs/lab-10/lab/setup.md" in
let exam = "design/assessment/exam.md" in
let grading = "design/assessment/grading.md" in
let patches = "labs/lab-10/lab/exercises/exercise-04/" in
let opening = [c.trace-behavior, c.reconcile-metric, c.judge-compliance, c.interpret-ci-run] in
let diagnosis = [c.reproduce-discrepancy, c.trace-behavior, c.diagnose-discrepancy] in
let repair = [c.evaluate-check, c.evaluate-repairs, c.judge-compliance] in
let reset = { unresolved = "Restore the same faulty revision and seed without losing evidence" } in
let step = fun n label => point "exam" label & { exercise = "EX-0%{n}", timing = "unknown" } in
let task = fun n label src target action level aid scope_ help =>
  event (step n label) src target action level aid scope_ help & { evidence | force = "authored" }
in
let assess = fun n section target level scope_ help =>
  task n section (ex n ++ "#" ++ section) target "check" level "independent" scope_ help
in
let due = fun src target level scope_ help =>
  event end src target "check" level "independent" scope_ help
in
{
  # Draft sections are not scheduled operations. Only the submission deadline is fixed.
  operations = [],
  readings = [],
  entry = [],
  diagnostics = [],
  assumptions = [
    { item = c.trace-behavior, source = plan ++ " · requires, check", scope = "Prior handler investigation expected. No diagnostic of independent boundary selection." },
    { item = c.evaluate-repairs, source = plan ++ " · requires, limit", scope = "Earlier counting and quality practice precede the workshop. Supplied examples do not establish independent case design." },
  ],
  intrinsic = [
    {
      item = c.diagnose-discrepancy,
      requires = [
        {
          item = c.trace-behavior,
          performance = "apply",
          source = "design/competencies/cmp/diagnose-discrepancy.md#L12-L18",
          reason = "The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations.",
        }
      ],
    }
  ],
  events = [
    quiz "1" c.trace-behavior "apply" "Trace related events across services",
    quiz "2" c.reconcile-metric "apply" "Count distinct failed requests",
    quiz "3" c.reconcile-metric "explain" "Explain dashboard and log disagreement",
    quiz "4" c.judge-compliance "apply" "Judge the reliability claim from a load trial",
    quiz "5" c.interpret-ci-run "apply" "Identify the journeys executed by CI",
    event
      (point "lecture" "Incident review")
      (lecture ++ " · focus")
      { unresolved = "Reassess engineering tradeoffs after constraints change" }
      "practise"
      "changed-case"
      "unknown"
      "Explain the lost benefit and remaining cost"
      "Incident and alternatives unspecified.",
    task
      "2"
      "Copy preparation"
      (setup ++ "#prepare-the-copies")
      t.git.id
      "assume"
      "procedure"
      "guided"
      "Record revision and check cleanliness"
      "Commands supplied. Extracted copies exclude .git.",
    task
      "2"
      "Start dev"
      (setup ++ "#L16-L32")
      t.docker-compose.id
      "practise"
      "procedure"
      "guided"
      "Start one copy at a time"
      "Commands provided. Ports shared, volumes separated by directory.",
    task
      "2"
      "Run labels"
      (setup ++ "#L16-L26")
      { unresolved = "Distinguish the original commit from a copy label" }
      "assume"
      "explain"
      "unknown"
      "Identify the tested state"
      "REVISION uses the copy name during startup.",
    assess "2" "evidence-check" c.run-known-revision "procedure" "Verify startup and separate copies" "Setup recipe available. No independent environment design.",
    task
      "3"
      "Case reset"
      (setup ++ "#run-the-cases")
      reset
      "practise"
      "procedure"
      "guided"
      "Save observations and reset votes and poll states"
      "Supplied psql transaction retains logs and edits.",
    task
      "3"
      "Storage inspection"
      (setup ++ "#L44-L53")
      t.psql.id
      "practise"
      "procedure"
      "guided"
      "Inspect current choices"
      "Optional table command. No SQL authoring requirement.",
    task
      "3"
      "Request match"
      (setup ++ "#match-a-request")
      t.openobserve.id
      "practise"
      "procedure"
      "guided"
      "Match response ID to a log event"
      "Filter and fallback Compose logs supplied. Publication can lag.",
    task
      "3"
      "Results requirement"
      "labs/lab-10/docs/functional-requirements/fr/FR-005.md#behavior"
      r.principles.latest-accepted-update.id
      "assume"
      "apply"
      "independent"
      "Predict both counts after closure"
      "Only current votes in the selected poll count. Include zeros.",
    assess "3" "draft-exercise" c.reproduce-discrepancy "apply" "Reproduce the failure and working comparison" "Cases supplied.",
    assess "3" "draft-exercise" c.trace-behavior "apply" "Match observations for the same input" "Request lookup guided. Student interprets the evidence.",
    assess "3" "submission" c.diagnose-discrepancy "explain" "Distinguish competing explanations" "Record revision, inputs and observations.",
    task
      "4"
      "Separate trials"
      (setup ++ "#compare-repairs")
      reset
      "assume"
      "procedure"
      "guided"
      "Apply each candidate to its own faulty baseline"
      "Stop, reset and rebuild instructions supplied. Preserve evidence.",
    assess "4" "draft-exercise" c.evaluate-repairs "apply" "Choose a distinguishing input and test both candidates" "Patches available from the start. The input decision remains individual.",
    assess "4" "draft-exercise" c.judge-compliance "apply" "Verify the chosen repair on both original cases" "Compare fresh baselines with repaired behavior.",
    assess "4" "submission" c.communicate-evidence "explain" "Submit predictions, observations and repair rationale" "Report and applied repair due before leaving.",
    due (exam ++ "#L27-L31") c.diagnose-discrepancy "apply" "Predict conflicting observations and identify disconfirming evidence" "Access to diffs allowed.",
    due (exam ++ "#L32-L37") c.evaluate-check "apply" "Expose an accepted violation and adapt the check" "Run the revision against both results. An incomplete check is promised.",
    due (grading ++ "#L33-L37") c.evaluate-repairs "apply" "Justify candidate verdicts against the requirements" "Separately tested patches and comparison evidence required.",
    due (exam ++ "#L43-L59") c.communicate-evidence "explain" "Report conditions, observations, decision and limits" "Proposed report prompts available.",
    due
      (exam ++ "#L86-L99")
      { unresolved = "Confirm frozen submission revision and receipt time" }
      "procedure"
      "Confirm receipt"
      "Timing sheet specifies evidence but gives no submission command.",
    event
      (point "software-project" "2026 bug report" & { timing = "unknown" })
      "external/swp_26/Repository_Requirements.md#L126-L132"
      c.communicate-evidence
      "practise"
      "apply"
      "unknown"
      "Document reproducible steps, environment, expected and actual behavior and fix criteria"
      "Template requirement. No prior proficiency inferred.",
  ],
  reviews = [
    review
      start
      (ex "1" ++ "#submission")
      "authored"
      "partial"
      opening
      "Quiz handover"
      "Submit before investigation. EX-01 and the opening quiz describe one sitting.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-10.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Final quiz"
      "Four Week 9 actions and Week 8 CI recall. Cross-service tracing extends the single-process example.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-10.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Question evidence"
      "Coverage table only. No actual stimuli or alternatives.",
    review
      end
      (lecture ++ " · focus")
      "authored"
      "unavailable"
      diagnosis
      "Lecture"
      "No incident walkthrough or supporting slides beyond the focus.",
    review
      end
      (exam ++ "#L13-L26")
      "planned"
      "partial"
      repair
      "References"
      "Requirements read during the investigation. References and visible changes allowed. No earlier reading deadline. Individual work without peers or AI.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check"
      "authored"
      "partial"
      repair
      "Prior preparation"
      "Earlier practice supplies an example input and patch commands. Independent selection and separate workspace management remain uncertain.",
    review
      end
      (grading ++ "#L81-L109")
      "authored"
      "partial"
      repair
      "Practice reading"
      "Illustrates alternative explanations and comparison from equal seeds. Requires interpreting update order. No guaranteed completion or equivalence to the prototype.",
    review
      end
      "labs/lab-10/README.md#run-the-prototype"
      "authored"
      "partial"
      [c.run-known-revision, t.docker-compose.id]
      "Working starter"
      "Dev setup, build and test commands provided. A working start precedes fault injection.",
    review
      end
      "labs/lab-10/backend/presentation/http.py#L55-L70"
      "authored"
      "partial"
      diagnosis
      "Correlation"
      "Response and event share ID and revision. Background delivery can fail independently.",
    review
      end
      "labs/lab-10/backend/application/use_cases.py#L51-L53"
      "authored"
      "partial"
      diagnosis
      "Results boundary"
      "Distinguish repository inputs from computed output.",
    review
      end
      "labs/lab-10/backend/infrastructure/postgres.py#L78-L84"
      "authored"
      "partial"
      diagnosis
      "Stored choices"
      "Poll-filtered current choices feed the calculation.",
    review
      end
      "labs/lab-10/backend/tests/test_app.py#L50-L76"
      "authored"
      "partial"
      repair
      "Existing check"
      "Changed vote, stored choices and results sampled. No explicit designation as the assigned incomplete exam check.",
    review
      end
      (patches ++ "change.patch#L1-L8")
      "authored"
      "partial"
      repair
      "Fault"
      "Prototype change targets the tally function. No claim about the final assigned incident.",
    review
      end
      (patches ++ "candidate-a.patch#L1-L8")
      "authored"
      "partial"
      repair
      "First candidate"
      "Apply to the faulty copy and compare with requirements.",
    review
      end
      (patches ++ "candidate-b.patch#L1-L12")
      "authored"
      "partial"
      repair
      "Second candidate"
      "Use a separate faulty copy and the same initial data.",
    review
      end
      (exam ++ "#L86-L99")
      "planned"
      "partial"
      diagnosis
      "Timing"
      "15-minute quiz followed by 165 flexible minutes. The timing sheet cannot prove exact operation order.",
    review
      end
      "assessment/exam.md#L50-L65"
      "planned"
      "partial"
      repair
      "Sitting preparation"
      "Variant isolation, reset and receipt rehearsal proposed. Assigned package and live submission service unverified.",
    review
      end
      (exam ++ "#L61-L74")
      "planned"
      "partial"
      repair
      "Optional early defense"
      "Only after submission if a slot exists. No universal Week 10 changed-case defense assumed.",
    review
      end
      "external/swp_26/Assignment_03.md#L81"
      "planned"
      "partial"
      [c.communicate-evidence]
      "Software Project"
      "Historical bug report template expectation. Exam report prompts do not require creating an issue.",
  ],
}
