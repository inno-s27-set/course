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
let setup = "labs/lab-10/lab/setup.md" in
let exam = "design/assessment/exam.md" in
let grading = "design/assessment/grading.md" in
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
}
